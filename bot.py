import logging
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from config import BOT_TOKEN, DEFAULT_MODEL, DEFAULT_TEMPERATURE, DEFAULT_MAX_TOKENS
import context_manager
import api_client

# Логирование в консоль
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "👋 Привет! Я бот с ИИ и памятью контекста.\n\n"
        "Просто пиши сообщения — я буду помнить историю.\n\n"
        "Команды:\n"
        "/reset — очистить контекст\n"
        "/stats — статистика диалога\n\n"
        "Также можно написать: «очистить контекст»"
    )


@dp.message(Command("reset"))
async def cmd_reset(message: Message):
    context_manager.clear_context(message.from_user.id)
    logger.info(f"🧹 /reset user_id={message.from_user.id}")
    await message.answer("🧹 Контекст очищен. Начинаем с чистого листа!")


@dp.message(Command("stats"))
async def cmd_stats(message: Message):
    stats = context_manager.get_stats(message.from_user.id)
    await message.answer(
        f"📊 Контекст:\n"
        f"• Сообщений: {stats['messages_count']}\n"
        f"• ≈ токенов: {stats['approx_tokens']}\n"
        f"• Модель: {DEFAULT_MODEL}\n"
        f"• temperature: {DEFAULT_TEMPERATURE}\n"
        f"• max_tokens: {DEFAULT_MAX_TOKENS}"
    )


@dp.message(F.text)
async def handle_text(message: Message):
    user_id = message.from_user.id
    text = message.text.strip()

    # Магическая фраза
    if text.lower() == "очистить контекст":
        context_manager.clear_context(user_id)
        logger.info(f"🧹 'очистить контекст' user_id={user_id}")
        await message.answer("🧹 Контекст очищен!")
        return

    # Сохраняем сообщение пользователя
    context_manager.add_message(user_id, "user", text)
    messages = context_manager.get_context(user_id)

    thinking = await message.answer("⏳ Думаю...")

    try:
        result = await api_client.ask_llm(messages=messages)
        # Сохраняем ответ в контекст
        context_manager.add_message(user_id, "assistant", result["content"])

        await thinking.delete()
        await message.answer(result["content"])

    except Exception as e:
        logger.error(f"Ошибка для user_id={user_id}: {e}")
        await thinking.edit_text(f"❌ Ошибка при обращении к ИИ:\n<code>{e}</code>")


async def main():
    logger.info("🚀 Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())