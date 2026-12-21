# Быстрый старт

Короткий путь от нуля до рабочего запроса. Хотите просто попробовать ИИ? [Откройте веб-чат](https://app.kitai-api.ru) после регистрации — ключ не нужен. Эта инструкция предназначена для интеграции через API.

## 1. Аккаунт и ключ

Создайте аккаунт на [app.kitai-api.ru](https://app.kitai-api.ru), откройте раздел «Ключи» и выпустите ключ.

- Ключ начинается с `sk-kitai-` и показывается один раз.
- Храните его в менеджере секретов или переменной окружения.
- Для каждого сервиса лучше выпускать отдельный ключ и ставить на него лимит расходов.

Не вводите реальный ключ в команды, попадающие в историю терминала. Файл .env сам по себе не загружается примерами: передавайте переменную окружения через менеджер секретов или приватную настройку. При утечке отзовите ключ и выпустите новый.

## 2. Адрес и авторизация

```
POST https://api.kitai-api.ru/v1/chat/completions
Authorization: Bearer sk-kitai-...
Content-Type: application/json
```

Формат запроса и ответа совпадает с OpenAI Chat Completions. Если проект уже работает с SDK OpenAI, поменяйте `base_url` и ID модели.

## 3. Первый запрос

Bash: введите ключ (ввод скрыт). Запрос тарифицируется по текущей цене.

```bash
read -rs KITAI_API_KEY; export KITAI_API_KEY

printf 'Authorization: Bearer %s\n' "$KITAI_API_KEY" | \
  curl --disable --fail-with-body --proto '=https' https://api.kitai-api.ru/v1/chat/completions \
  -H @- \
  -H "Content-Type: application/json" \
  -d '{"model":"deepseek-v4-flash","messages":[{"role":"user","content":"Привет"}]}'
```

Текст ответа лежит в `choices[0].message.content`, расход токенов — в `usage`.

```json
{
  "id": "chatcmpl-...",
  "object": "chat.completion",
  "model": "deepseek-v4-flash",
  "choices": [
    {
      "index": 0,
      "message": { "role": "assistant", "content": "Здравствуйте!" },
      "finish_reason": "stop"
    }
  ],
  "usage": { "prompt_tokens": 12, "completion_tokens": 8, "total_tokens": 20 }
}
```

## 4. Python и Node.js

Установите официальный SDK OpenAI:

```bash
pip install openai
# или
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
    messages=[{"role": "user", "content": "Привет"}],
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
  messages: [{ role: "user", content: "Привет" }],
});
console.log(answer.choices[0].message.content);
```

Готовые файлы: [`examples/python_openai.py`](../../examples/python_openai.py), [`examples/node_openai.mjs`](../../examples/node_openai.mjs).

## 5. Стриминг

Добавьте `stream: true`. Сервер вернёт `text/event-stream` с кусками `data: {...}` и финальной строкой `data: [DONE]`.

```python
stream = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[{"role": "user", "content": "Короткий план запуска."}],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
```

В curl добавьте `-N`, чтобы отключить буферизацию. Полный пример: [`examples/python_stream.py`](../../examples/python_stream.py).

## 6. Смена модели

Меняется одна строка — ID модели. Остальной код остаётся прежним.

```python
model="claude-sonnet-5"   # или qwen3.8-max, glm-5.3, gpt-6-sol, gemini-3.8-flash
```

ID чувствительны к регистру. Актуальный список — в [каталоге](https://kitai-api.ru/models.html) и в [`docs/models.md`](../models.md).

## 7. Лимиты, бюджет и ошибки

- Баланс общий на аккаунт; у каждого ключа может быть свой лимит расходов.
- Когда ключ достигает лимита, запросы по нему останавливаются. Остальные ключи работают.
- Расход виден в кабинете по каждому запросу: модель, токены, стоимость, дата и время.
- Коды ошибок и что делать: [`docs/errors.md`](../errors.md).

## 8. MCP для агентов

В репозитории есть MCP-сервер для Claude Code, Claude Desktop, Cursor и VS Code. Установка и настройка: [`mcp/README.md`](../../mcp/README.md).

## Поддержка

Telegram: [@SkynetAIbiz_bot](https://t.me/SkynetAIbiz_bot). Для счетов юрлицам: [kitai-api.ru/business.html](https://kitai-api.ru/business.html).
