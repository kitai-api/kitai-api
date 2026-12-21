<p align="center">
  <img src="assets/logo.svg" width="72" height="72" alt="Китай-API">
</p>

<h1 align="center">Китай-API</h1>

<p align="center">
  <strong>AI chat and one OpenAI-compatible API. Pay in rubles.</strong><br>
  DeepSeek, Qwen, GLM, Kimi, MiMo, Hunyuan, Claude, GPT, Gemini and Grok —
  one account, one balance, chat or API.
</p>

<p align="center">
  <a href="https://kitai-api.ru">Website</a> ·
  <a href="https://app.kitai-api.ru">Console</a> ·
  <a href="docs/quickstart.md">Quickstart</a> ·
  <a href="https://kitai-api.ru/models.html">Model catalog</a> ·
  <a href="https://kitai-api.ru/status.html">Status</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/API-OpenAI--compatible-0b0b0c" alt="OpenAI-compatible API">
  <img src="https://img.shields.io/badge/MCP-server-e60000" alt="MCP server included">
  <img src="https://img.shields.io/badge/license-MIT-0b0b0c" alt="MIT license">
</p>

**[Русская документация и быстрый старт →](README.ru.md)**

## Get started

**[Open Китай-API →](https://app.kitai-api.ru)**

- **Try the AI chat in your browser:** sign in, open the chat, select a model. No API key is needed for the web chat.
- **Build with the API:** create a key in the console, then use an OpenAI-compatible SDK or the MCP connector for your agents.

Both paths use the same account and balance. Pay in rubles by Russian card, SBP, or invoice for companies.

[Current models and prices](https://kitai-api.ru/models.html) · [API quickstart](docs/quickstart.md)

[![API walkthrough from the previous release](assets/demo-poster.png)](assets/demo.mp4)

*The demo shows the API workflow. Use the updated MCP install instructions below.*

|  |  |
| --- | --- |
| Endpoint | `https://api.kitai-api.ru/v1` |
| Auth | `Authorization: Bearer sk-kitai-...` |
| Format | OpenAI Chat Completions, streaming included |
| Catalog | Live catalog and status on the site |
| Payment | RUB: card, SBP, invoice with VAT 22% |
| Agents | MCP server for Claude Code, Claude Desktop, Cursor, VS Code |

## Why teams use it

- **One API instead of ten accounts.** No separate contracts with each vendor, no foreign cards, no per-vendor SDKs.
- **OpenAI-compatible.** Existing SDKs, libraries and tools keep working after changing the base URL and the model ID.
- **Routing and failover.** The gateway sends each request to an available provider and falls back to a backup channel when the primary fails.
- **Rubles and paperwork.** Card, SBP, or an invoice with VAT 22%, UPD 5.03 and EDO for companies.
- **MCP built in.** A small server connects the catalog to Claude Code, Claude Desktop, Cursor and VS Code.
- **Control.** Per-key spend limits, usage in the console, keys revocable from the console.

## First request

**1. Create an account and a key.** Issue the key in [app.kitai-api.ru](https://app.kitai-api.ru) and store it securely.

**2. Send a request.**

```bash
# Bash: enter the key without writing it into shell history.
read -rs KITAI_API_KEY; export KITAI_API_KEY

printf 'Authorization: Bearer %s\n' "$KITAI_API_KEY" | \
  curl --disable --fail-with-body --proto '=https' https://api.kitai-api.ru/v1/chat/completions \
  -H @- \
  -H "Content-Type: application/json" \
  -d '{"model":"deepseek-v4-flash","messages":[{"role":"user","content":"Hello"}]}'
```

Python with the official OpenAI SDK:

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

Streaming, error handling and more examples: [examples/](examples/) and [docs/quickstart.md](docs/quickstart.md).

## MCP server

The repo ships a small MCP server with two tools: `kitai_chat` sends a prompt to an available chat model, `kitai_models` lists the IDs available to the key.

Claude Code (after loading the key into your environment):

```bash
claude mcp add kitai-api \
  --env KITAI_API_KEY="$KITAI_API_KEY" \
  -- uvx --from "git+https://github.com/kitai-api/kitai-api.git@58cd0a8d6e667f042f02913255b6f8f55e950e95#subdirectory=mcp" kitai-api-mcp
```

Claude Desktop, Cursor and VS Code configs: [mcp/README.md](mcp/README.md).

MCP configuration may store the key in plaintext. Use a separate limited key; never commit a config containing it. The install is pinned to a specific commit.

## Models and prices

See the [live catalog](https://kitai-api.ru/models.html) and console for current prices in rubles and availability. Rates and model availability can change; check them before sending a request. [Example model IDs](docs/models.md) help with integration, and `GET /v1/models` lists the models available to your key.

## For companies

- Invoice from 5,000 ₽, VAT 22%.
- UPD 5.03 and an act of reconciliation every month.
- EDO or paper documents.
- A contract for larger volumes and individual terms.

The operator is ООО «Торговый Дом Мир Машин» (INN 2700063909, OGRN 1262700000859). Details: [kitai-api.ru/business.html](https://kitai-api.ru/business.html).

## Documentation

- [Quickstart](docs/quickstart.md) — account, key, first request, streaming.
- [Model catalog](docs/models.md) — IDs and families.
- [Errors](docs/errors.md) — status codes and what to do.
- [FAQ](docs/faq.md) — payments, data, limits, support.
- [MCP server](mcp/README.md) — install and configuration.

Russian versions: [README.ru.md](README.ru.md) and [docs/ru/quickstart.md](docs/ru/quickstart.md).

## Security

- Keys start with `sk-kitai-` and are shown once. Keep them server-side; do not put them in frontend code or public repositories.
- Revoke a leaked key in the console and issue a new one. Replace the key in all integrations.
- According to the service policy, the usage log does not store request content; the log stores the model, tokens, cost and time. Details: [kitai-api.ru/security.html](https://kitai-api.ru/security.html).
- Found a vulnerability in this repository? See [SECURITY.md](SECURITY.md).

## License and legal

Code and examples in this repository are released under the [MIT License](LICENSE). The Китай-API name, logo and text are © 2026 ООО «Торговый Дом Мир Машин».

Китай-API is an independent service. It is not an official partner, representative or agent of DeepSeek, Alibaba, Zhipu AI, Moonshot AI, Xiaomi, Tencent, Anthropic, OpenAI, Google or xAI. All trademarks belong to their owners.
