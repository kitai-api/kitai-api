<p align="center">
  <img src="assets/logo.svg" width="72" height="72" alt="Китай-API">
</p>

<h1 align="center">Китай-API</h1>

<p align="center">
  <strong>ИИ-модели в одном сервисе: чат на сайте и API. Оплата в рублях.</strong><br>
  DeepSeek, Qwen, GLM, Kimi, MiMo, Hunyuan, Claude, GPT, Gemini и Grok —
  один аккаунт, единый баланс, OpenAI-совместимый API.
</p>

<p align="center">
  <a href="https://kitai-api.ru">Сайт</a> ·
  <a href="https://app.kitai-api.ru">Кабинет</a> ·
  <a href="docs/ru/quickstart.md">Быстрый старт</a> ·
  <a href="https://kitai-api.ru/models.html">Каталог моделей</a> ·
  <a href="https://kitai-api.ru/status.html">Статус</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/API-OpenAI--совместимый-0b0b0c" alt="API, совместимый с OpenAI">
  <img src="https://img.shields.io/badge/MCP-сервер-e60000" alt="MCP-сервер в комплекте">
  <img src="https://img.shields.io/badge/лицензия-MIT-0b0b0c" alt="Лицензия MIT">
</p>

## Начать работу

**[Открыть Китай-API →](https://app.kitai-api.ru)**

- **Чат с ИИ:** зарегистрируйтесь и откройте чат прямо на сайте — API-ключ не нужен. Выберите модель и начните диалог.
- **Для разработчиков и агентов:** создайте API-ключ в кабинете и подключите свой код, Claude Code, Cursor или другое совместимое приложение.

У обоих сценариев один аккаунт и общий баланс. Оплата в рублях: карта РФ, СБП или счёт для компаний.

[Актуальные модели и цены](https://kitai-api.ru/models.html) · [Интеграция API](docs/ru/quickstart.md) · [English](README.md)

[![Демонстрация API (видеоверсия прежнего релиза)](assets/demo-poster.png)](assets/demo.mp4)

*Демо показывает сценарий API. Для установки MCP используйте свежие инструкции ниже.*

|  |  |
| --- | --- |
| Адрес | `https://api.kitai-api.ru/v1` |
| Авторизация | `Authorization: Bearer sk-kitai-...` |
| Формат | OpenAI Chat Completions, со стримингом |
| Каталог | Актуальный список и статус на сайте |
| Оплата | Рубли: карта, СБП, счёт с НДС 22% |
| Агенты | MCP-сервер для Claude Code, Claude Desktop, Cursor, VS Code |

## Почему выбирают

- **Один API вместо десяти аккаунтов.** Не нужно заключать договор с каждым вендором, искать зарубежную карту и ставить отдельный SDK.
- **Совместимость с OpenAI.** Существующие SDK и инструменты продолжают работать: меняются base URL и ID модели.
- **Маршрутизация и резерв.** Шлюз отправляет запрос к доступному провайдеру, а при сбое переключается на резервный канал.
- **Рубли и документы.** Карта, СБП или счёт с НДС 22%, УПД 5.03 и ЭДО для юрлиц.
- **MCP в комплекте.** Небольшой сервер подключает каталог к Claude Code, Claude Desktop, Cursor и VS Code.
- **Контроль.** Лимит расходов на каждый ключ, расход в кабинете, отзыв ключа в один клик.

## Первый запрос

**1. Создайте аккаунт и ключ.** Ключ выдаётся в [кабинете](https://app.kitai-api.ru). Сразу сохраните его в менеджере секретов.

**2. Отправьте запрос.**

```bash
# Bash: введите ключ без сохранения в истории команд.
read -rs KITAI_API_KEY; export KITAI_API_KEY

printf 'Authorization: Bearer %s\n' "$KITAI_API_KEY" | \
  curl --disable --fail-with-body --proto '=https' https://api.kitai-api.ru/v1/chat/completions \
  -H @- \
  -H "Content-Type: application/json" \
  -d '{"model":"deepseek-v4-flash","messages":[{"role":"user","content":"Привет"}]}'
```

Python с официальным SDK OpenAI:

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

Стриминг, обработка ошибок и другие примеры: [examples/](examples/) и [docs/ru/quickstart.md](docs/ru/quickstart.md).

## MCP-сервер

В репозитории лежит небольшой MCP-сервер с двумя инструментами: `kitai_chat` отправляет запрос к доступной текстовой модели, `kitai_models` показывает ID, доступные ключу.

Claude Code (после загрузки ключа в переменную окружения):

```bash
claude mcp add kitai-api \
  --env KITAI_API_KEY="$KITAI_API_KEY" \
  -- uvx --from "git+https://github.com/kitai-api/kitai-api.git@58cd0a8d6e667f042f02913255b6f8f55e950e95#subdirectory=mcp" kitai-api-mcp
```

Конфиги для Claude Desktop, Cursor и VS Code: [mcp/README.md](mcp/README.md).

Конфигурация MCP может сохранять ключ открытым текстом. Используйте отдельный ключ с лимитом; не добавляйте конфигурацию с реальным ключом в Git. Установка закреплена на проверяемом коммите.

## Модели и цены

Актуальная стоимость в рублях и доступность — в [живом каталоге](https://kitai-api.ru/models.html) и кабинете. Тарифы и состав моделей меняются; перед запросом проверьте текущую цену. [Примеры ID моделей](docs/models.md) пригодятся для интеграции, а `GET /v1/models` покажет список, доступный вашему ключу.

## Юрлицам

- Счёт от 5 000 ₽, НДС 22%.
- УПД 5.03 и акт сверки каждый месяц.
- ЭДО или бумажные документы.
- Договор на большие объёмы и индивидуальные условия.

Оператор — ООО «Торговый Дом Мир Машин» (ИНН 2700063909, ОГРН 1262700000859). Подробности: [kitai-api.ru/business.html](https://kitai-api.ru/business.html).

## Документация

- [Быстрый старт](docs/ru/quickstart.md) — аккаунт, ключ, первый запрос, стриминг.
- [Каталог моделей](docs/models.md) — ID и семейства.
- [Ошибки](docs/errors.md) — коды и что делать.
- [Вопросы и ответы](docs/faq.md) — оплата, данные, лимиты, поддержка.
- [MCP-сервер](mcp/README.md) — установка и настройка.

English version: [README.md](README.md).

## Безопасность

- Ключи начинаются с `sk-kitai-` и показываются один раз. Держите их на сервере, не вставляйте в код фронтенда и публичные репозитории.
- Если ключ утёк, отзовите его в кабинете и выпустите новый. Замените ключ во всех интеграциях.
- По политике сервиса содержание запросов в журнале использования не хранится: там остаются модель, токены, стоимость и время. Подробности: [kitai-api.ru/security.html](https://kitai-api.ru/security.html).
- Нашли уязвимость в этом репозитории? Смотрите [SECURITY.md](SECURITY.md).

## Лицензия и правовая информация

Код и примеры в репозитории распространяются по [лицензии MIT](LICENSE). Название «Китай-API», логотип и тексты — © 2026 ООО «Торговый Дом Мир Машин».

Китай-API — независимый сервис. Он не является официальным партнёром, представителем или агентом DeepSeek, Alibaba, Zhipu AI, Moonshot AI, Xiaomi, Tencent, Anthropic, OpenAI, Google или xAI. Все торговые марки принадлежат их владельцам.
