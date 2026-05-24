from typing import Dict, List
from config import MAX_CONTEXT_MESSAGES

# In-memory хранилище: user_id → список сообщений
_user_contexts: Dict[int, List[dict]] = {}


def get_context(user_id: int) -> List[dict]:
    """Вернуть копию истории сообщений пользователя."""
    return list(_user_contexts.get(user_id, []))


def add_message(user_id: int, role: str, content: str) -> None:
    """Добавить сообщение в контекст и обрезать при переполнении."""
    if user_id not in _user_contexts:
        _user_contexts[user_id] = []

    _user_contexts[user_id].append({"role": role, "content": content})

    # Оставляем только последние N*2 сообщений (user + assistant)
    limit = MAX_CONTEXT_MESSAGES * 2
    if len(_user_contexts[user_id]) > limit:
        _user_contexts[user_id] = _user_contexts[user_id][-limit:]


def clear_context(user_id: int) -> None:
    """Полностью очистить контекст пользователя."""
    _user_contexts[user_id] = []


def get_stats(user_id: int) -> dict:
    """Простая статистика контекста."""
    messages = get_context(user_id)
    approx_tokens = int(sum(len(m["content"].split()) for m in messages) * 1.3)
    return {"messages_count": len(messages), "approx_tokens": approx_tokens}