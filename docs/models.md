# Model catalog

Example model IDs for `https://api.kitai-api.ru/v1`. IDs are case-sensitive.

Use the [live model catalog](https://kitai-api.ru/models.html) and console for current prices in rubles. The list below contains example IDs; availability and rates can change. Query `GET /v1/models` with your API key for the accessible models.

Availability depends on the key and on the live status of the provider. Check [kitai-api.ru/status.html](https://kitai-api.ru/status.html).

## DeepSeek

| Model | ID |
| --- | --- |
| DeepSeek Flash (alias) | `deepseek-flash` |
| DeepSeek V4-Flash | `deepseek-v4-flash` |
| DeepSeek V4-Pro | `deepseek-v4-pro` |
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash` |

Check the console for any time-dependent pricing before sending requests.

## Qwen

| Model | ID |
| --- | --- |
| Qwen 3.7 Max | `qwen3.7-max` |
| Qwen 3.8 Flash | `qwen3.8-flash` |
| Qwen 3.8 Max | `qwen3.8-max` |

## GLM

| Model | ID |
| --- | --- |
| GLM 5.1 | `glm-5.1` |
| GLM 5.2 | `glm-5.2` |
| GLM 5.3 | `glm-5.3` |
| GLM 5.3 Flash | `glm-5.3-flash` |
| GLM 5.3 FlashX | `glm-5.3-flashx` |

## Kimi, MiMo, Hunyuan

| Model | ID |
| --- | --- |
| Kimi K3 | `kimi-k3` |
| MiMo V2.5 | `mimo-v2.5` |
| MiMo V2.5 Pro | `mimo-v2.5-pro` |
| MiMo V2.6 Flash | `mimo-v2.6-flash` |
| MiMo V2.6 Pro | `mimo-v2.6-pro` |
| Hunyuan 3 | `hy3` |
| Hunyuan 4 Preview | `hy4-preview` |

## Claude

| Model | ID |
| --- | --- |
| Claude Fable 5 | `claude-fable-5` |
| Claude Fable 5.1 | `claude-fable-5-1` |
| Claude Haiku 4.5 | `claude-haiku-4-5-20251001` |
| Claude Opus 4.6 | `claude-opus-4-6` |
| Claude Opus 4.7 | `claude-opus-4-7` |
| Claude Opus 4.8 | `claude-opus-4-8` |
| Claude Opus 5 | `claude-opus-5` |
| Claude Opus 5.5 | `claude-opus-5-5` |
| Claude Sonnet 4.6 | `claude-sonnet-4-6` |
| Claude Sonnet 5 | `claude-sonnet-5` |
| Claude Sonnet 5.5 | `claude-sonnet-5-5` |

## GPT

| Model | ID |
| --- | --- |
| GPT-5.5 | `gpt-5.5` |
| GPT-5.6 Sol | `gpt-5.6-sol` |
| GPT-5.6 Terra | `gpt-5.6-terra` |
| GPT-6 Astra | `gpt-6-astra` |
| GPT-6 Sol | `gpt-6-sol` |
| GPT-6.1 Sol | `gpt-6.1-sol` |

## Gemini

| Model | ID |
| --- | --- |
| Gemini 2.5 Flash | `gemini-2.5-flash` |
| Gemini 2.5 Pro | `gemini-2.5-pro` |
| Gemini 3 Flash | `gemini-3-flash` |
| Gemini 3.1 Pro Preview | `gemini-3.1-pro-preview` |
| Gemini 3.6 Flash | `gemini-3.6-flash` |
| Gemini 3.7 Flash | `gemini-3.7-flash` |
| Gemini 3.8 Flash | `gemini-3.8-flash` |

## Grok

| Model | ID |
| --- | --- |
| Grok 4.5 | `grok-4.5` |
| Grok 4.6 | `grok-4.6` |
| Grok 4.7 | `grok-4.7` |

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
