import logging
import httpx
from openai import AsyncOpenAI

from config import (
    OPENAI_API_KEY, GENAPI_KEY, GENAPI_URL,
    DEFAULT_MODEL, DEFAULT_TEMPERATURE, DEFAULT_MAX_TOKENS,
    PROVIDER, SYSTEM_PROMPT,
)

logger = logging.getLogger(__name__)

# Инициализация клиента OpenAI (используется и для GenAPI при совместимом API)
openai_client = AsyncOpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None


async def ask_llm(
    messages: list,
    model: str = DEFAULT_MODEL,
    temperature: float = DEFAULT_TEMPERATURE,
    max_tokens: int = DEFAULT_MAX_TOKENS,
) -> dict:
    """
    Отправить запрос к LLM и вернуть {"content": ..., "usage": {...}}.
    """
    full_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages

    logger.info(
        f"📡 Запрос | provider={PROVIDER} | model={model} | "
        f"temp={temperature} | max_tokens={max_tokens} | "
        f"messages={len(full_messages)}"
    )

    try:
        if PROVIDER == "openai":
            response = await openai_client.chat.completions.create(
                model=model,
                messages=full_messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            content = response.choices[0].message.content
            usage = {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            }
        else:
            # GenAPI через HTTP (requests-стиль, но асинхронно через httpx)
            async with httpx.AsyncClient(timeout=60.0) as client:
                resp = await client.post(
                    f"{GENAPI_URL}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {GENAPI_KEY}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": model,
                        "messages": full_messages,
                        "temperature": temperature,
                        "max_tokens": max_tokens,
                        "is_sync": True,
                    },
                )
                resp.raise_for_status()
                data = resp.json()
                content = data["choices"][0]["message"]["content"]
                usage = data.get("usage", {})

        logger.info(f"✅ Ответ | total_tokens={usage.get('total_tokens', '?')}")
        return {"content": content, "usage": usage}

    except Exception as e:
        logger.error(f"❌ Ошибка API: {e}", exc_info=True)
        raise