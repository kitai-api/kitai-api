# Китай-API MCP server

A small [Model Context Protocol](https://modelcontextprotocol.io) server that lets an agent call available chat models from the Китай-API catalog through the public OpenAI-compatible endpoint.

Two tools:

| Tool | What it does |
| --- | --- |
| `kitai_chat` | Sends a prompt to an available chat model and returns the answer with token usage. |
| `kitai_models` | Lists the model IDs available to the current key. |

The server is a client: it only calls `https://api.kitai-api.ru/v1`. It has no access to the Китай-API backend and contains no service code.

The commands below install the 1.0.1 credential-handling update at an immutable Git commit. Updating main cannot change that installed source. Review a new commit or official release before upgrading.

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- A Китай-API key from [app.kitai-api.ru](https://app.kitai-api.ru)

## Install

### Claude Code

First load a dedicated key into your environment (Bash example; the input is hidden). The client may persist the value in its private MCP configuration.

```bash
read -rs KITAI_API_KEY; export KITAI_API_KEY
claude mcp add kitai-api \
  --env KITAI_API_KEY="$KITAI_API_KEY" \
  -- uvx --from "git+https://github.com/kitai-api/kitai-api.git@58cd0a8d6e667f042f02913255b6f8f55e950e95#subdirectory=mcp" kitai-api-mcp
```

### Claude Desktop

Add this configuration with your own dedicated key to the private `claude_desktop_config.json` (macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`, Windows: `%APPDATA%\Claude\claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "kitai-api": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/kitai-api/kitai-api.git@58cd0a8d6e667f042f02913255b6f8f55e950e95#subdirectory=mcp",
        "kitai-api-mcp"
      ],
      "env": {
        "KITAI_API_KEY": "sk-kitai-your-key"
      }
    }
  }
}
```

### Cursor

Add to your private `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "kitai-api": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/kitai-api/kitai-api.git@58cd0a8d6e667f042f02913255b6f8f55e950e95#subdirectory=mcp",
        "kitai-api-mcp"
      ],
      "env": {
        "KITAI_API_KEY": "sk-kitai-your-key"
      }
    }
  }
}
```

### VS Code

Add to private/user-specific MCP configuration in VS Code. If using a workspace `.vscode/mcp.json`, keep it untracked and never share actual keys:

```json
{
  "servers": {
    "kitai-api": {
      "type": "stdio",
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/kitai-api/kitai-api.git@58cd0a8d6e667f042f02913255b6f8f55e950e95#subdirectory=mcp",
        "kitai-api-mcp"
      ],
      "env": {
        "KITAI_API_KEY": "sk-kitai-your-key"
      }
    }
  }
}
```

### From a local clone

```bash
git clone https://github.com/kitai-api/kitai-api.git
cd kitai-api/mcp
uv sync --locked
read -rs KITAI_API_KEY; export KITAI_API_KEY
uv run --locked kitai-api-mcp
```

## Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `KITAI_API_KEY` | — | Key from the console. Required. |
| `KITAI_BASE_URL` | `https://api.kitai-api.ru` | Only the official HTTPS origin is accepted; an optional /v1 suffix is normalized. Redirects are refused. |
| `KITAI_DEFAULT_MODEL` | `deepseek-v4-flash` | Model used when `kitai_chat` gets no model. |

## Example session

```text
You: List the models I can use.
Agent → kitai_models()

You: Ask DeepSeek V4-Flash to compare two delivery tariffs.
Agent → kitai_chat(prompt="...", model="deepseek-v4-flash")
```

## Development

```bash
cd mcp
uv sync --extra dev
uv run pytest
```

## Security and credentials

- The key is read from the process environment on each request. It is not accepted as a tool argument or placed in a prompt, URL or JSON request body.
- Only `https://api.kitai-api.ru` is allowed. No redirects are followed.
- A missing, placeholder or malformed key fails locally before a request is sent. API authentication errors are returned without retrying.
- The client masks exact occurrences of its configured key in returned HTTP bodies. Do not treat this as protection against every possible secret disclosure.
- JSON examples use placeholders. MCP hosts can keep credentials in plaintext; use a secret manager or private config, a separate per-integration key, and a spend limit. Never commit configs containing real keys. Revoke and reissue a leaked key.
- See [SECURITY.md](../SECURITY.md) for private vulnerability reporting.
