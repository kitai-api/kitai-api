import io
import json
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

