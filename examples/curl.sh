#!/usr/bin/env bash
# First request to Китай-API. Requires curl and Python 3.
# Set KITAI_API_KEY securely in the environment first.
set -euo pipefail

: "${KITAI_API_KEY:?Set KITAI_API_KEY first}"
if [[ ! "${KITAI_API_KEY}" =~ ^[A-Za-z0-9._~+/-]+=*$ || "${KITAI_API_KEY}" == sk-kitai-your-key ]]; then
  printf '%s\n' 'Set a real KITAI_API_KEY from https://app.kitai-api.ru.' >&2
  exit 1
fi
MODEL="${KITAI_MODEL:-deepseek-v4-flash}"
payload="$(python3 -c 'import json,sys; print(json.dumps({"model":sys.argv[1],"messages":[{"role":"user","content":"Hello"}]}))' "$MODEL")"

# Pass the Authorization header via stdin, not via curl's command-line arguments.
printf 'Authorization: Bearer %s\n' "$KITAI_API_KEY" |
  curl --disable --silent --show-error --fail-with-body --proto '=https' \
    --header @- --header 'Content-Type: application/json' \
    --data "$payload" https://api.kitai-api.ru/v1/chat/completions
