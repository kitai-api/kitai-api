# FAQ

## Is Китай-API an official vendor service?

No. It is an independent gateway. It is not an official partner, representative or agent of DeepSeek, Alibaba, Zhipu AI, Moonshot AI, Xiaomi, Tencent, Anthropic, OpenAI, Google or xAI. Trademarks belong to their owners.

## Which models are available?

The catalog includes Chinese and Western model families, such as DeepSeek, Qwen, GLM, Kimi, MiMo, Hunyuan, Claude, GPT, Gemini and Grok, plus image generation. See [example IDs](models.md) and the [live catalog](https://kitai-api.ru/models.html).

## How do I pay?

- Russian card or SBP for individuals.
- Invoice with VAT 22% for companies and sole proprietors, from 5,000 ₽.
- UPD 5.03 and an act of reconciliation every month; EDO or paper.

Details: [kitai-api.ru/business.html](https://kitai-api.ru/business.html).

## Do I need a foreign card or a VPN?

No foreign card is required. The service is designed for customers in Russia and bills in rubles.

## Can I try the AI without creating an API key?

Yes. Sign in at [app.kitai-api.ru](https://app.kitai-api.ru) and open the web chat. The web chat and API use the same account balance. API keys are needed for external applications, SDKs and MCP.

## Is the API compatible with OpenAI?

Yes. The endpoint is `https://api.kitai-api.ru/v1` and the request/response shape matches Chat Completions. Change `base_url` and the model ID in existing code.

## Does it support streaming?

Yes. Pass `stream: true` and read `text/event-stream`. See [quickstart.md](quickstart.md#5-streaming).

## Are my requests logged?

The usage log stores the model, token counts, cost, date and time. Request content is not written to the log. See [kitai-api.ru/security.html](https://kitai-api.ru/security.html).

## How do I limit spending?

Set a spend limit on each key in the console. When the limit is reached, requests with that key stop; the rest of the account keeps working.

## What happens if a provider fails?

The gateway routes the request to an available provider and falls back to a backup channel. Availability is shown on the [status page](https://kitai-api.ru/status.html).

## Can I use it from an agent?

Yes. The repository includes an MCP server for Claude Code, Claude Desktop, Cursor and VS Code: [mcp/README.md](../mcp/README.md).

## Where do I get support?

Telegram: [@SkynetAIbiz_bot](https://t.me/SkynetAIbiz_bot). For invoices and contracts, use the form on [kitai-api.ru/business.html](https://kitai-api.ru/business.html).
