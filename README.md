# Telegram AI Bot

Telegram-бот для общения с AI-моделями (OpenAI, GenAPI и др.).

## 📋 Требования

- Python 3.8+
- Telegram Bot Token
- API ключи провайдеров (OpenAI, GenAPI)

## 🚀 Установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd <project-directory>
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Создайте файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

5. Настройте переменные окружения в `.env`:
- `BOT_TOKEN` — токен вашего Telegram-бота (получить у [@BotFather](https://t.me/botfather))
- `PROVIDER` — провайдер AI (`openai` или `genapi`)
- `OPENAI_API_KEY` — ключ OpenAI (если выбран openai)
- `GENAPI_KEY` — ключ GenAPI (если выбран genapi)
- `GENAPI_URL` — URL API GenAPI
- `DEFAULT_MODEL` — модель по умолчанию
- `DEFAULT_TEMPERATURE` — температура генерации (0.0–2.0)
- `DEFAULT_MAX_TOKENS` — максимум токенов в ответе
- `MAX_CONTEXT_MESSAGES` — размер контекстного окна
- `SYSTEM_PROMPT` — системный промпт

## 🏃 Запуск

```bash
python bot.py
```

Бот запустится и будет готов к обработке сообщений.

## ⚙️ Конфигурация

Основные настройки находятся в файле `.env`:

| Переменная | Описание |
|------------|----------|
| `BOT_TOKEN` | Токен Telegram-бота |
| `PROVIDER` | Провайдер AI (`openai`/`genapi`) |
| `OPENAI_API_KEY` | API ключ OpenAI |
| `GENAPI_KEY` | API ключ GenAPI |
| `GENAPI_URL` | URL GenAPI |
| `DEFAULT_MODEL` | Модель по умолчанию |
| `DEFAULT_TEMPERATURE` | Температура генерации |
| `DEFAULT_MAX_TOKENS` | Лимит токенов |
| `MAX_CONTEXT_MESSAGES` | Глубина контекста |
| `SYSTEM_PROMPT` | Системное сообщение |

## 📁 Структура проекта

```
.
├── bot.py              # Основной файл бота
├── api_client.py       # Клиент для работы с AI API
├── config.py           # Загрузка конфигурации
├── context_manager.py  # Управление контекстом диалога
├── requirements.txt    # Зависимости Python
├── .env.example        # Пример конфигурации
└── README.md           # Документация
```

## 🛠 Технологии

- **aiogram** — асинхронный фреймворк для Telegram-ботов
- **openai** — официальный SDK OpenAI
- **httpx** — асинхронный HTTP-клиент
- **python-dotenv** — загрузка переменных окружения

