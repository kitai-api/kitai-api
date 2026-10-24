# Китай-API MCP server

A small [Model Context Protocol](https://modelcontextprotocol.io) server that lets an agent call any model from the Китай-API catalog through one OpenAI-compatible endpoint.

Two tools:

| Tool | What it does |
| --- | --- |
| `kitai_chat` | Sends a prompt to a model and returns the answer with token usage. |
| `kitai_models` | Lists the model IDs available to the current key. |

The server is a client: it only calls `https://api.kitai-api.ru/v1`. It has no access to the Китай-API backend and contains no service code.

The commands below pin the `v1.0.0` tag, so an update to `main` cannot change what you install. Replace `v1.0.0` with a newer tag when one is released.

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- A Китай-API key from [app.kitai-api.ru](https://app.kitai-api.ru)

## Install

### Claude Code

```bash
claude mcp add kitai-api \
  --env KITAI_API_KEY=sk-kitai-your-key \
  -- uvx --from "git+https://github.com/kitai-api/kitai-api.git@v1.0.0#subdirectory=mcp" kitai-api-mcp
```

### Claude Desktop

Add this to `claude_desktop_config.json` (macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`, Windows: `%APPDATA%\Claude\claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "kitai-api": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/kitai-api/kitai-api.git@v1.0.0#subdirectory=mcp",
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

Add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "kitai-api": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/kitai-api/kitai-api.git@v1.0.0#subdirectory=mcp",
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

Add to `.vscode/mcp.json` in the workspace:

```json
{
  "servers": {
    "kitai-api": {
      "type": "stdio",
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/kitai-api/kitai-api.git@v1.0.0#subdirectory=mcp",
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
uv sync
KITAI_API_KEY=sk-kitai-your-key uv run kitai-api-mcp
```

## Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `KITAI_API_KEY` | — | Key from the console. Required. |
| `KITAI_BASE_URL` | `https://api.kitai-api.ru` | API base URL. Must be HTTPS with an ASCII host; redirects are refused. |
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

## Security

- The key is read from the environment and sent only to `api.kitai-api.ru`.
- Do not commit keys, configs with real keys, or logs containing them.
- Revoke a leaked key in the console immediately and issue a new one.
