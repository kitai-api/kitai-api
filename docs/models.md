# Model catalog

Model IDs accepted by `https://api.kitai-api.ru/v1`. IDs are case-sensitive.

Prices are in rubles including VAT, per 1 million tokens, as of 22 October 2026. They are for reference. The current price is always in the [model catalog](https://kitai-api.ru/models.html) and in the console. Where the price is not published, the console shows the rate before you send a request.

Availability depends on the key and on the live status of the provider. Check [kitai-api.ru/status.html](https://kitai-api.ru/status.html).

## DeepSeek

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| DeepSeek Flash (alias) | `deepseek-flash` | in console | in console |
| DeepSeek V4-Flash | `deepseek-v4-flash` | 30 | 120 |
| DeepSeek V4-Pro | `deepseek-v4-pro` | 132 | 400 |
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash` | in console | in console |

DeepSeek has a peak window. The peak rate is double the off-peak rate.

## Qwen

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| Qwen 3.7 Max | `qwen3.7-max` | in console | in console |
| Qwen 3.8 Flash | `qwen3.8-flash` | in console | in console |
| Qwen 3.8 Max | `qwen3.8-max` | 405 | 1 200 |

## GLM

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| GLM 5.1 | `glm-5.1` | in console | in console |
| GLM 5.2 | `glm-5.2` | in console | in console |
| GLM 5.3 | `glm-5.3` | 280 | 880 |
| GLM 5.3 Flash | `glm-5.3-flash` | in console | in console |
| GLM 5.3 FlashX | `glm-5.3-flashx` | in console | in console |

## Kimi, MiMo, Hunyuan

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| Kimi K3 | `kimi-k3` | in console | in console |
| MiMo V2.5 | `mimo-v2.5` | in console | in console |
| MiMo V2.5 Pro | `mimo-v2.5-pro` | in console | in console |
| MiMo V2.6 Flash | `mimo-v2.6-flash` | in console | in console |
| MiMo V2.6 Pro | `mimo-v2.6-pro` | in console | in console |
| Hunyuan 3 | `hy3` | in console | in console |
| Hunyuan 4 Preview | `hy4-preview` | in console | in console |

## Claude

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| Claude Fable 5 | `claude-fable-5` | in console | in console |
| Claude Fable 5.1 | `claude-fable-5-1` | in console | in console |
| Claude Haiku 4.5 | `claude-haiku-4-5-20251001` | 145 | 735 |
| Claude Opus 4.6 | `claude-opus-4-6` | in console | in console |
| Claude Opus 4.7 | `claude-opus-4-7` | in console | in console |
| Claude Opus 4.8 | `claude-opus-4-8` | in console | in console |
| Claude Opus 5 | `claude-opus-5` | 735 | 3 700 |
| Claude Opus 5.5 | `claude-opus-5-5` | in console | in console |
| Claude Sonnet 4.6 | `claude-sonnet-4-6` | in console | in console |
| Claude Sonnet 5 | `claude-sonnet-5` | 305 | 1 500 |
| Claude Sonnet 5.5 | `claude-sonnet-5-5` | in console | in console |

## GPT

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| GPT-5.5 | `gpt-5.5` | in console | in console |
| GPT-5.6 Sol | `gpt-5.6-sol` | in console | in console |
| GPT-5.6 Terra | `gpt-5.6-terra` | in console | in console |
| GPT-6 Astra | `gpt-6-astra` | in console | in console |
| GPT-6 Sol | `gpt-6-sol` | 305 | 1 500 |
| GPT-6.1 Sol | `gpt-6.1-sol` | in console | in console |

## Gemini

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| Gemini 2.5 Flash | `gemini-2.5-flash` | in console | in console |
| Gemini 2.5 Pro | `gemini-2.5-pro` | in console | in console |
| Gemini 3 Flash | `gemini-3-flash` | in console | in console |
| Gemini 3.1 Pro Preview | `gemini-3.1-pro-preview` | in console | in console |
| Gemini 3.6 Flash | `gemini-3.6-flash` | in console | in console |
| Gemini 3.7 Flash | `gemini-3.7-flash` | in console | in console |
| Gemini 3.8 Flash | `gemini-3.8-flash` | in console | in console |

## Grok

| Model | ID | Input, ₽ / 1M | Output, ₽ / 1M |
| --- | --- | ---: | ---: |
| Grok 4.5 | `grok-4.5` | in console | in console |
| Grok 4.6 | `grok-4.6` | in console | in console |
| Grok 4.7 | `grok-4.7` | 305 | 890 |

## Image generation

| Model | ID |
| --- | --- |
| GPT Image 2 | `gpt-image-2` |
| GPT Image 2.5 Flare | `gpt-image-2.5-flare` |
| GPT Image 2.5 Sunburst | `gpt-image-2.5-sunburst` |

Image models use a separate request format and are billed per image. The console shows the current rate.

## How to choose

| Task | Start with |
| --- | --- |
| High-volume classification, extraction, short answers | `deepseek-v4-flash`, `glm-5.3-flash`, `qwen3.8-flash` |
| Complex reasoning, code, long agent chains | `deepseek-v4-pro`, `claude-sonnet-5`, `claude-opus-5` |
| Long documents and bilingual CN ↔ RU work | `qwen3.8-max` |
| A different writing style | `glm-5.3`, `kimi-k3`, `mimo-v2.6-pro` |

Switching models is one line of code. The API format stays the same.
