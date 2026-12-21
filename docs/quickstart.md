# Quickstart

The short path from zero to a working API request. To try the AI without code, [open the web console](https://app.kitai-api.ru) and use the chat after registration; no API key is needed for web chat.

## 1. Account and key

Create an account at [app.kitai-api.ru](https://app.kitai-api.ru), open the **Keys** section and issue a key.

- The key starts with `sk-kitai-` and is shown once.
- Store it in a secret manager or an environment variable.
- Use a separate key for each service and set a spend limit on each key.

Do not paste real keys into commands saved to shell history. The examples do not auto-load .env: inject the environment variable using a secret manager or private configuration. Revoke and reissue a leaked key.

## 2. Endpoint and authentication

```
POST https://api.kitai-api.ru/v1/chat/completions
Authorization: Bearer sk-kitai-...
Content-Type: application/json
```

The request and response format matches OpenAI Chat Completions. If a project already uses the OpenAI SDK, change `base_url` and the model ID.

## 3. First request

Bash: enter the key without echoing it. Requests are billed at the current rate.

```bash
read -rs KITAI_API_KEY; export KITAI_API_KEY

printf 'Authorization: Bearer %s\n' "$KITAI_API_KEY" | \
  curl --disable --fail-with-body --proto '=https' https://api.kitai-api.ru/v1/chat/completions \
  -H @- \
  -H "Content-Type: application/json" \
  -d '{"model":"deepseek-v4-flash","messages":[{"role":"user","content":"Hello"}]}'
```

The response contains the text in `choices[0].message.content` and token counts in `usage`.

```json
{
  "id": "chatcmpl-...",
  "object": "chat.completion",
  "model": "deepseek-v4-flash",
  "choices": [
    {
      "index": 0,
      "message": { "role": "assistant", "content": "Hello!" },
      "finish_reason": "stop"
    }
  ],
  "usage": { "prompt_tokens": 12, "completion_tokens": 8, "total_tokens": 20 }
}
```

## 4. Python and Node.js

Install the official OpenAI SDK:

```bash
pip install openai
# or
npm install openai
```

Python:

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.kitai-api.ru/v1",
    api_key=os.environ["KITAI_API_KEY"],
)

answer = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[{"role": "user", "content": "Hello"}],
)
print(answer.choices[0].message.content)
```

Node.js:

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://api.kitai-api.ru/v1",
  apiKey: process.env.KITAI_API_KEY,
});

const answer = await client.chat.completions.create({
  model: "deepseek-v4-flash",
  messages: [{ role: "user", content: "Hello" }],
});
console.log(answer.choices[0].message.content);
```

Ready-to-run files: [`examples/python_openai.py`](../examples/python_openai.py), [`examples/node_openai.mjs`](../examples/node_openai.mjs).

## 5. Streaming

Add `stream: true`. The server returns `text/event-stream` with `data: {...}` chunks and a final `data: [DONE]`.

```python
stream = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[{"role": "user", "content": "A short launch plan."}],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
```

In curl add `-N` to disable buffering. Full example: [`examples/python_stream.py`](../examples/python_stream.py).

## 6. Switching models

Change one string — the model ID. The rest of the code stays the same.

```python
model="claude-sonnet-5"   # or qwen3.8-max, glm-5.3, gpt-6-sol, gemini-3.8-flash
```

The IDs are case-sensitive. The current list is in the [model catalog](https://kitai-api.ru/models.html) and in [`docs/models.md`](models.md).

## 7. Limits, budget and errors

- The balance is shared across the account; each key can have its own spend limit.
- When a key reaches its limit, requests with that key stop. Other keys keep working.
- Usage is visible in the console per request: model, tokens, cost, date and time.
- Error codes and fixes: [`docs/errors.md`](errors.md).

## 8. MCP for agents

The repository includes an MCP server for Claude Code, Claude Desktop, Cursor and VS Code. Install and configuration: [`mcp/README.md`](../mcp/README.md).

## Support

Telegram: [@SkynetAIbiz_bot](https://t.me/SkynetAIbiz_bot). For company invoices: [kitai-api.ru/business.html](https://kitai-api.ru/business.html).
