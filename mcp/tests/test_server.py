import io
import json
import urllib.error
import urllib.request

import pytest

from kitai_api_mcp import server


def test_build_messages_without_system():
    assert server._build_messages("hello") == [{"role": "user", "content": "hello"}]


def test_build_messages_with_system():
    assert server._build_messages("hello", " be brief ") == [
        {"role": "system", "content": "be brief"},
        {"role": "user", "content": "hello"},
    ]


def test_format_chat_returns_text_and_usage():
    body = json.dumps(
        {
            "model": "deepseek-v4-flash",
            "choices": [{"message": {"role": "assistant", "content": "Hi there"}}],
            "usage": {"prompt_tokens": 10, "completion_tokens": 4},
        }
    )
    result = server._format_chat(body, "deepseek-v4-flash")
    assert result.startswith("Hi there")
    assert "input 10" in result
    assert "output 4" in result


def test_format_chat_reads_error_message():
    body = json.dumps({"error": {"message": "invalid key"}})
    assert server._format_chat(body, "m") == "Китай-API error: invalid key"


def test_format_models_sorts_ids():
    body = json.dumps({"data": [{"id": "qwen3.8-max"}, {"id": "deepseek-v4-flash"}]})
    result = server._format_models(body)
    assert "deepseek-v4-flash" in result
    assert result.index("deepseek-v4-flash") < result.index("qwen3.8-max")
    assert "(2)" in result


def test_missing_key_is_reported(monkeypatch):
    monkeypatch.delenv("KITAI_API_KEY", raising=False)
    status, body = server._http_request("/v1/models")
    assert status == 0
    assert "KITAI_API_KEY" in body


def test_chat_tool_uses_api(monkeypatch):
    def fake_request(path, payload=None):
        assert path == "/v1/chat/completions"
        assert payload["model"] == "deepseek-v4-flash"
        assert payload["messages"] == [{"role": "user", "content": "hello"}]
        return 200, json.dumps(
            {
                "model": "deepseek-v4-flash",
                "choices": [{"message": {"content": "Hello!"}}],
                "usage": {"prompt_tokens": 5, "completion_tokens": 2},
            }
        )

    monkeypatch.setattr(server, "_http_request", fake_request)
    assert server.kitai_chat("hello").startswith("Hello!")


def test_models_tool_uses_api(monkeypatch):
    monkeypatch.setattr(
        server,
        "_http_request",
        lambda path, payload=None: (200, json.dumps({"data": [{"id": "glm-5.3"}]})),
    )
    assert "glm-5.3" in server.kitai_models()


def test_base_url_accepts_https(monkeypatch):
    monkeypatch.setenv("KITAI_BASE_URL", "https://api.kitai-api.ru/")
    assert server._base_url() == "https://api.kitai-api.ru"


def test_base_url_rejects_http(monkeypatch):
    monkeypatch.setenv("KITAI_API_KEY", "sk-test")
    monkeypatch.setenv("KITAI_BASE_URL", "http://api.kitai-api.ru")
    status, body = server._http_request("/v1/models")
    assert status == 0
    assert "https" in body


def test_base_url_rejects_credentials(monkeypatch):
    monkeypatch.setenv("KITAI_BASE_URL", "https://user:pass@api.kitai-api.ru")
    with pytest.raises(server._ConfigError):
        server._base_url()


def test_base_url_rejects_query(monkeypatch):
    monkeypatch.setenv("KITAI_BASE_URL", "https://api.kitai-api.ru/?x=1")
    with pytest.raises(server._ConfigError):
        server._base_url()


def test_base_url_rejects_invalid_port(monkeypatch):
    monkeypatch.setenv("KITAI_BASE_URL", "https://api.kitai-api.ru:notaport")
    with pytest.raises(server._ConfigError):
        server._base_url()


def test_base_url_rejects_percent_encoded_host(monkeypatch):
    monkeypatch.setenv("KITAI_BASE_URL", "https://api%0A.kitai-api.ru")
    with pytest.raises(server._ConfigError):
        server._base_url()


def test_base_url_rejects_non_ascii_host(monkeypatch):
    monkeypatch.setenv("KITAI_BASE_URL", "https://китай-апи.рф")
    with pytest.raises(server._ConfigError):
        server._base_url()


def test_base_url_rejects_invalid_ipv6(monkeypatch):
    monkeypatch.setenv("KITAI_BASE_URL", "https://[::1")
    with pytest.raises(server._ConfigError):
        server._base_url()


def test_read_body_truncates_large_response():
    body = server._read_body(io.BytesIO(b"x" * (server.MAX_RESPONSE_BYTES + 10)))
    assert body.endswith(f"[response truncated at {server.MAX_RESPONSE_BYTES} bytes]")
    assert len(body) < server.MAX_RESPONSE_BYTES + 100


def test_read_body_keeps_small_response():
    assert server._read_body(io.BytesIO(b"hello")) == "hello"


def test_redirects_are_refused():
    handler = server._NoRedirect()
    request = urllib.request.Request("https://api.kitai-api.ru/v1/models")
    with pytest.raises(server._RedirectRefused):
        handler.redirect_request(
            request, None, 302, "Found", {}, "https://evil.example/v1/models"
        )



def test_base_url_accepts_sdk_suffix(monkeypatch):
    monkeypatch.setenv("KITAI_BASE_URL", "https://api.kitai-api.ru/v1/")
    assert server._base_url() == "https://api.kitai-api.ru"


@pytest.mark.parametrize("endpoint", [
    "https://example.com",
    "https://api.kitai-api.ru.example.com",
    "https://api.kitai-api.ru:444",
    "https://api.kitai-api.ru/custom",
    "https://api.kitai-api.ru\n",
])
def test_unofficial_endpoint_never_opens_connection(monkeypatch, endpoint):
    monkeypatch.setenv("KITAI_BASE_URL", endpoint)
    monkeypatch.setenv("KITAI_API_KEY", "sk-test")
    monkeypatch.setattr(urllib.request, "build_opener", lambda *a: pytest.fail("network call"))
    status, body = server._http_request("/v1/models")
    assert status == 0
    assert "sk-test" not in body


@pytest.mark.parametrize("key", ["", "sk-kitai-your-key", "sk-test\nother", "sk test", "ключ"])
def test_invalid_key_never_opens_connection(monkeypatch, key):
    monkeypatch.setenv("KITAI_API_KEY", key)
    monkeypatch.setattr(urllib.request, "build_opener", lambda *a: pytest.fail("network call"))
    assert server._http_request("/v1/models")[0] == 0


def test_authenticated_request_is_limited_to_official_origin(monkeypatch):
    key = "sk-test-secret"
    monkeypatch.setenv("KITAI_API_KEY", " " + key + " ")
    monkeypatch.setenv("KITAI_BASE_URL", "https://api.kitai-api.ru/v1")
    requests = []

    class Response(io.BytesIO):
        status = 200

    class Opener:
        def open(self, request, timeout):
            requests.append(request)
            return Response(json.dumps({"data": [], "echo": key}).encode())

    def build_opener(handler):
        assert isinstance(handler, server._NoRedirect)
        return Opener()

    monkeypatch.setattr(urllib.request, "build_opener", build_opener)
    status, body = server._http_request("/v1/models")
    assert status == 200 and key not in body and "[REDACTED]" in body
    status, _ = server._http_request("/v1/chat/completions", {"model": "m"})
    assert status == 200
    assert [(r.full_url, r.get_method()) for r in requests] == [
        ("https://api.kitai-api.ru/v1/models", "GET"),
        ("https://api.kitai-api.ru/v1/chat/completions", "POST"),
    ]
    assert all(r.get_header("Authorization") == "Bearer " + key for r in requests)
    assert key.encode() not in requests[1].data


def test_http_error_does_not_echo_key(monkeypatch):
    key = "sk-test-secret"
    monkeypatch.setenv("KITAI_API_KEY", key)
    monkeypatch.delenv("KITAI_BASE_URL", raising=False)

    class Opener:
        def open(self, request, timeout):
            raise urllib.error.HTTPError(
                request.full_url, 401, "Unauthorized", {},
                io.BytesIO(json.dumps({"error": {"message": "Invalid " + key}}).encode()),
            )

    monkeypatch.setattr(urllib.request, "build_opener", lambda *a: Opener())
    result = server.kitai_models()
    assert "401" in result and "[REDACTED]" in result and key not in result


def test_redirect_message_does_not_echo_target():
    handler = server._NoRedirect()
    request = urllib.request.Request("https://api.kitai-api.ru/v1/models")
    with pytest.raises(server._RedirectRefused) as exc:
        handler.redirect_request(
            request, None, 302, "Found", {}, "https://evil.example/?key=sk-test-secret"
        )
    assert "sk-test-secret" not in str(exc.value)
