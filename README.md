<p align="center">
  <img src="assets/logo.svg" width="72" height="72" alt="Китай-API">
</p>

<h1 align="center">Китай-API</h1>

<p align="center">
  <strong>One OpenAI-compatible API for the models you actually use.</strong><br>
  DeepSeek, Qwen, GLM, Kimi, MiMo, Hunyuan, Claude, GPT, Gemini and Grok —
  one key, one balance, payment in rubles.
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

![Китай-API demo](assets/demo.gif)

[Full 60-second demo with sound (MP4, 7.6 MB)](assets/demo.mp4)

Китай-API is a Russian API gateway to the models teams actually use. It speaks the OpenAI Chat Completions format: change `base_url`, put a key from the console, and the same code runs on DeepSeek, Qwen, GLM, Kimi, MiMo, Hunyuan, Claude, GPT, Gemini and Grok.

Payment is in rubles — Russian cards, SBP, or an invoice with VAT for companies.

|  |  |
| --- | --- |
| Endpoint | `https://api.kitai-api.ru/v1` |
| Auth | `Authorization: Bearer sk-kitai-...` |
| Format | OpenAI Chat Completions, streaming included |
| Catalog | More than 30 models, live status on the site |
| Payment | RUB: card, SBP, invoice with VAT 22% |
| Agents | MCP server for Claude Code, Claude Desktop, Cursor, VS Code |

## Why teams use it

- **One API instead of ten accounts.** No separate contracts with each vendor, no foreign cards, no per-vendor SDKs.
- **OpenAI-compatible.** Existing SDKs, libraries and tools keep working after changing the base URL and the model ID.
- **Routing and failover.** The gateway sends each request to an available provider and falls back to a backup channel when the primary fails.
- **Rubles and paperwork.** Card, SBP, or an invoice with VAT 22%, UPD 5.03 and EDO for companies.
- **MCP built in.** A small server connects the catalog to Claude Code, Claude Desktop, Cursor and VS Code.
- **Control.** Per-key spend limits, usage in the console, keys revoked instantly.

## First request

**1. Create an account and a key.** The key starts with `sk-kitai-`, is shown once, and lives in [app.kitai-api.ru](https://app.kitai-api.ru).

**2. Send a request.**

```bash
export KITAI_API_KEY="sk-kitai-your-key"

curl https://api.kitai-api.ru/v1/chat/completions \
  -H "Authorization: Bearer ${KITAI_API_KEY}" \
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

The repo ships a small MCP server with two tools: `kitai_chat` sends a prompt to any model, `kitai_models` lists the IDs available to the key.

Claude Code:

```bash
claude mcp add kitai-api \
  --env KITAI_API_KEY=sk-kitai-your-key \
  -- uvx --from "git+https://github.com/kitai-api/kitai-api.git@v1.0.0#subdirectory=mcp" kitai-api-mcp
```

Claude Desktop, Cursor and VS Code configs: [mcp/README.md](mcp/README.md).

## Models and prices

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| DeepSeek V4-Flash | `deepseek-v4-flash` | 30 | 120 |
| DeepSeek V4-Pro | `deepseek-v4-pro` | 132 | 400 |
| GLM 5.3 | `glm-5.3` | 280 | 880 |
| Qwen 3.8 Max | `qwen3.8-max` | 405 | 1 200 |
| Claude Haiku 4.5 | `claude-haiku-4-5-20251001` | 145 | 735 |
| Claude Sonnet 5 | `claude-sonnet-5` | 305 | 1 500 |
| Claude Opus 5 | `claude-opus-5` | 735 | 3 700 |
| GPT-6 Sol | `gpt-6-sol` | 305 | 1 500 |
| Grok 4.7 | `grok-4.7` | 305 | 890 |

Prices are in rubles including VAT, per 1 million tokens, as of 22 October 2026. They are for reference: the current price is always in the [model catalog](https://kitai-api.ru/models.html) and in the console. DeepSeek has a peak window; the peak rate is double. Models without a published price are billed at the rate shown in the console.

The full catalog includes Kimi, MiMo, Hunyuan and image generation. The complete list of model IDs with notes is in [docs/models.md](docs/models.md).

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
- Revoke a leaked key in the console and issue a new one. The old key stops working immediately.
- The service does not write request content to the usage log; the log stores the model, tokens, cost and time. Details: [kitai-api.ru/security.html](https://kitai-api.ru/security.html).
- Found a vulnerability in this repository? See [SECURITY.md](SECURITY.md).

## License and legal

Code and examples in this repository are released under the [MIT License](LICENSE). The Китай-API name, logo and text are © 2026 ООО «Торговый Дом Мир Машин».

Китай-API is an independent service. It is not an official partner, representative or agent of DeepSeek, Alibaba, Zhipu AI, Moonshot AI, Xiaomi, Tencent, Anthropic, OpenAI, Google or xAI. All trademarks belong to their owners.
