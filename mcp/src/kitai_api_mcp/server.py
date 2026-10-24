"""MCP server for Китай-API.

The server exposes two tools:

  kitai_chat   — send a prompt to any model in the catalog;
  kitai_models — list the model IDs available to the current key.

It talks only to the public OpenAI-compatible endpoint
https://api.kitai-api.ru/v1. The API key is read from KITAI_API_KEY and
never leaves the machine except in the Authorization header.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from mcp.server.mcpserver import MCPServer

DEFAULT_BASE_URL = "https://api.kitai-api.ru"
DEFAULT_MODEL = "deepseek-v4-flash"
USER_AGENT = "kitai-api-mcp/1.0"
MAX_RESPONSE_BYTES = 8 * 1024 * 1024


class _ConfigError(ValueError):
    """KITAI_BASE_URL is not a safe API endpoint."""


class _RedirectRefused(RuntimeError):
    """The API answered with a redirect. The key is never forwarded."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse redirects so the Authorization header cannot reach another origin."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        raise _RedirectRefused(
            f"Refusing redirect to {newurl}: the API key is only sent to the configured HTTPS endpoint."
        )

mcp = MCPServer(
    "kitai-api",
    title="Китай-API",
    description=(
        "One OpenAI-compatible API for DeepSeek, Qwen, GLM, Claude, GPT, "
        "Gemini and Grok. Payment in rubles."
    ),
    website_url="https://kitai-api.ru",
    version="1.0.0",
)


def _base_url() -> str:
    raw = os.environ.get("KITAI_BASE_URL", DEFAULT_BASE_URL).strip().rstrip("/")
    if not raw or any(ord(ch) < 32 for ch in raw):
        raise _ConfigError("KITAI_BASE_URL is empty or contains control characters")

    try:
        parsed = urllib.parse.urlsplit(raw)
    except ValueError as exc:
        raise _ConfigError("KITAI_BASE_URL is not a valid URL") from exc

    if parsed.scheme.lower() != "https":
        raise _ConfigError("KITAI_BASE_URL must use the https:// scheme")
    if not parsed.hostname:
        raise _ConfigError("KITAI_BASE_URL must include a host")
    if not parsed.hostname.isascii():
        raise _ConfigError("KITAI_BASE_URL host must be ASCII; use punycode for an IDN")
    if "%" in parsed.hostname:
        raise _ConfigError("KITAI_BASE_URL host must not be percent-encoded")
    if parsed.username is not None or parsed.password is not None:
        raise _ConfigError("KITAI_BASE_URL must not include a username or password")
    if parsed.query or parsed.fragment:
        raise _ConfigError("KITAI_BASE_URL must not include a query or fragment")
    try:
        parsed.port
    except ValueError as exc:
        raise _ConfigError("KITAI_BASE_URL has an invalid port") from exc

    return urllib.parse.urlunsplit(("https", parsed.netloc, parsed.path, "", ""))


def _api_key() -> str:
    return os.environ.get("KITAI_API_KEY", "").strip()


def _read_body(response: Any, limit: int = MAX_RESPONSE_BYTES) -> str:
    """Read at most ``limit`` bytes so a misbehaving endpoint cannot exhaust memory."""

    raw = response.read(limit + 1)
    truncated = len(raw) > limit
    text = raw[:limit].decode("utf-8", errors="replace")
    if truncated:
        text += f"\n\n[response truncated at {limit} bytes]"
    return text


def _http_request(path: str, payload: dict[str, Any] | None = None) -> tuple[int, str]:
    """Call the public API and return (status, body). Status 0 means no HTTP response."""

    key = _api_key()
    if not key:
        return 0, (
            "KITAI_API_KEY is not set. Create a key at https://app.kitai-api.ru "
            "and pass it in the environment."
        )

    try:
        base_url = _base_url()
    except _ConfigError as exc:
        return 0, str(exc)

    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "User-Agent": USER_AGENT,
    }
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(
        base_url + path,
        data=data,
        headers=headers,
        method="POST" if data is not None else "GET",
    )
    opener = urllib.request.build_opener(_NoRedirect())

    try:
        with opener.open(request, timeout=300) as response:
            return response.status, _read_body(response)
    except _RedirectRefused as exc:
        return 0, str(exc)
    except urllib.error.HTTPError as exc:
        return exc.code, _read_body(exc)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return 0, f"Request failed: {exc}"


def _build_messages(prompt: str, system: str = "") -> list[dict[str, str]]:
    messages: list[dict[str, str]] = []
    if system.strip():
        messages.append({"role": "system", "content": system.strip()})
    messages.append({"role": "user", "content": prompt})
    return messages


def _error_message(body: str) -> str:
    """Pull a readable message out of an API error body."""

    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return body.strip()[:500] or "empty response"

    error = data.get("error") if isinstance(data, dict) else None
    if isinstance(error, dict):
        return str(error.get("message") or error)
    if error:
        return str(error)
    return body.strip()[:500] or "empty response"


def _format_chat(body: str, fallback_model: str) -> str:
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return body.strip()

    if not isinstance(data, dict):
        return body.strip()

    if "error" in data:
        return f"Китай-API error: {_error_message(body)}"

    choices = data.get("choices") or []
    if not choices or not isinstance(choices[0], dict):
        return f"Unexpected response: {body.strip()[:500]}"

    message = choices[0].get("message") or {}
    text = message.get("content") or ""

    usage = data.get("usage") or {}
    if usage:
        text += (
            f"\n\n[model {data.get('model', fallback_model)}; "
            f"input {usage.get('prompt_tokens', '?')}, "
            f"output {usage.get('completion_tokens', '?')} tokens]"
        )
    return text


def _format_models(body: str) -> str:
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return body.strip()

    models = data.get("data") if isinstance(data, dict) else None
    if not isinstance(models, list):
        return f"Unexpected response: {body.strip()[:500]}"

    names = sorted(
        str(item.get("id"))
        for item in models
        if isinstance(item, dict) and item.get("id")
    )
    if not names:
        return "No models returned for this key."
    return f"Китай-API models ({len(names)}):\n" + "\n".join(f"- {name}" for name in names)


@mcp.tool()
def kitai_chat(prompt: str, model: str = "", system: str = "") -> str:
    """Send a prompt to a Китай-API model and return its answer.

    Args:
        prompt: The question or task.
        model: Model ID from the catalog. Defaults to deepseek-v4-flash.
        system: Optional system instruction.
    """

    model = model.strip() or os.environ.get("KITAI_DEFAULT_MODEL", DEFAULT_MODEL)
    payload = {"model": model, "messages": _build_messages(prompt, system)}
    status, body = _http_request("/v1/chat/completions", payload)
    if status != 200:
        return f"Китай-API error {status}: {_error_message(body)}"
    return _format_chat(body, model)


@mcp.tool()
def kitai_models() -> str:
    """List the model IDs available to the current Китай-API key."""

    status, body = _http_request("/v1/models")
    if status != 200:
        return f"Китай-API error {status}: {_error_message(body)}"
    return _format_models(body)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
