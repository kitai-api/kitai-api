#!/usr/bin/env bash
# First request to Китай-API.
# Set KITAI_API_KEY to a key from https://app.kitai-api.ru

set -euo pipefail

: "${KITAI_API_KEY:?Set KITAI_API_KEY first}"
MODEL="${KITAI_MODEL:-deepseek-v4-flash}"

curl -sS https://api.kitai-api.ru/v1/chat/completions \
  -H "Authorization: Bearer ${KITAI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{\"model\":\"${MODEL}\",\"messages\":[{\"role\":\"user\",\"content\":\"Hello\"}]}"
