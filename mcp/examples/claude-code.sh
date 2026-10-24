#!/usr/bin/env bash
# Register the Китай-API MCP server in Claude Code.
# Replace sk-kitai-your-key with a key from https://app.kitai-api.ru

set -euo pipefail

claude mcp add kitai-api \
  --env KITAI_API_KEY=sk-kitai-your-key \
  -- uvx --from "git+https://github.com/kitai-api/kitai-api.git@v1.0.0#subdirectory=mcp" kitai-api-mcp
