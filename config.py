import os
from dotenv import load_dotenv

load_dotenv()

# Токены
BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GENAPI_KEY = os.getenv("GENAPI_KEY")
GENAPI_URL = os.getenv("GENAPI_URL", "https://api.gen-api.ru/api/v1")

# Выбор провайдера: "openai" или "genapi"
PROVIDER = os.getenv("PROVIDER", "openai")

# Настройки модели
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-3.5-turbo")
DEFAULT_TEMPERATURE = float(os.getenv("DEFAULT_TEMPERATURE", "0.7"))
DEFAULT_MAX_TOKENS = int(os.getenv("DEFAULT_MAX_TOKENS", "1000"))
MAX_CONTEXT_MESSAGES = int(os.getenv("MAX_CONTEXT_MESSAGES", "10"))

# Системный промпт
SYSTEM_PROMPT = os.getenv(
    "SYSTEM_PROMPT",
    "Ты — полезный ассистент. Отвечай кратко, чётко и по делу."
)