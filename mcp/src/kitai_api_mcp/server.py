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
import re
import urllib.error
import urllib.request
from typing import Any

from mcp.server.mcpserver import MCPServer

DEFAULT_BASE_URL = "https://api.kitai-api.ru"
DEFAULT_MODEL = "deepseek-v4-flash"
USER_AGENT = "kitai-api-mcp/1.0.1"
MAX_RESPONSE_BYTES = 8 * 1024 * 1024


class _ConfigError(ValueError):
    """KITAI_BASE_URL is not a safe API endpoint."""


class _RedirectRefused(RuntimeError):
    """The API answered with a redirect. The key is never forwarded."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuse redirects so the Authorization header cannot reach another origin."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        raise _RedirectRefused(
            "Refusing API redirect: the key is only sent to https://api.kitai-api.ru."
        )

mcp = MCPServer(
    "kitai-api",
    title="Китай-API",
    description=(
        "One OpenAI-compatible API for DeepSeek, Qwen, GLM, Claude, GPT, "
        "Gemini and Grok. Payment in rubles."
    ),
    website_url="https://kitai-api.ru",
    version="1.0.1",
)


def _base_url() -> str:
    # The public connector is not a generic proxy. Normalize only the official
    # origin (with or without the OpenAI SDK's /v1 suffix).
    raw = os.environ.get("KITAI_BASE_URL", DEFAULT_BASE_URL)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in raw):
        raise _ConfigError("KITAI_BASE_URL must use the official HTTPS endpoint")
    if raw.strip().rstrip("/") not in (DEFAULT_BASE_URL, DEFAULT_BASE_URL + "/v1"):
        raise _ConfigError(
            "KITAI_BASE_URL must be https://api.kitai-api.ru (optional /v1 suffix)"
        )
    return DEFAULT_BASE_URL


def _api_key() -> str:
    key = os.environ.get("KITAI_API_KEY", "").strip()
    if not key or key == "sk-kitai-your-key":
        raise _ConfigError(
            "Set KITAI_API_KEY to a real key issued at https://app.kitai-api.ru."
        )
    # Do not impose an undocumented length or prefix; the gateway validates
    # the credential. Reject characters unsafe in an HTTP Bearer header.
    if not re.fullmatch(r"[A-Za-z0-9._~+/-]+=*", key):
        raise _ConfigError("KITAI_API_KEY contains invalid header characters")
    return key


def _redact_key(body: str, key: str) -> str:
    return body.replace(key, "[REDACTED]")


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

    try:
        key = _api_key()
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
            return response.status, _redact_key(_read_body(response), key)
    except _RedirectRefused as exc:
        return 0, str(exc)
    except urllib.error.HTTPError as exc:
        return exc.code, _redact_key(_read_body(exc), key)
    except (urllib.error.URLError, TimeoutError, OSError):
        return 0, "Request failed: check network connectivity and API status."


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
