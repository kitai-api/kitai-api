#!/usr/bin/env bash
# Register the Китай-API MCP server in Claude Code.
# Inject KITAI_API_KEY securely before running; the MCP host may persist it.

set -euo pipefail
: "${KITAI_API_KEY:?Set KITAI_API_KEY first}"
if [[ "$KITAI_API_KEY" == sk-kitai-your-key ]]; then
  printf '%s\n' 'Set a real KITAI_API_KEY first.' >&2; exit 1
fi

claude mcp add kitai-api \
  --env KITAI_API_KEY="$KITAI_API_KEY" \
  -- uvx --from "git+https://github.com/kitai-api/kitai-api.git@58cd0a8d6e667f042f02913255b6f8f55e950e95#subdirectory=mcp" kitai-api-mcp
