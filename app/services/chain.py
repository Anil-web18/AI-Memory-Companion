from langchain.schema import SystemMessage, HumanMessage, AIMessage
from app.services.llm import get_llm
from app.memory.memory_manager import search_memories, save_memory
from app.core.database import Conversation, SessionLocal

SYSTEM_TEMPLATE = """You are a personalized AI Memory Companion. You remember everything the user has shared with you across all sessions.

Relevant memories about this user:
{memories}

Use these memories to give personalized, context-aware responses. If the user shares new facts, preferences, goals, or habits, acknowledge them naturally.
"""


def _format_memories(memories: list[dict]) -> str:
    if not memories:
        return "No specific memories yet."
    return "\n".join(
        f"[{m['type'].upper()}] {m['content']} (relevance: {m['relevance_score']:.1f})"
        for m in memories
    )


def _get_recent_history(user_id: str, limit: int = 10) -> list:
    db = SessionLocal()
    try:
        rows = (
            db.query(Conversation)
            .filter(Conversation.user_id == user_id)
            .order_by(Conversation.created_at.desc())
            .limit(limit)
            .all()
        )
        rows.reverse()
        messages = []
        for r in rows:
            if r.role == "user":
                messages.append(HumanMessage(content=r.content))
            else:
                messages.append(AIMessage(content=r.content))
        return messages
    finally:
        db.close()


def _save_turn(user_id: str, user_msg: str, ai_msg: str) -> None:
    db = SessionLocal()
    try:
        db.add(Conversation(user_id=user_id, role="user", content=user_msg))
        db.add(Conversation(user_id=user_id, role="assistant", content=ai_msg))
        db.commit()
    finally:
        db.close()


def _auto_extract_memory(user_id: str, user_msg: str) -> None:
    msg_lower = user_msg.lower()
    keywords = {
        "fact": ["my name is", "i am", "i'm", "i work", "i live", "i study"],
        "preference": ["i like", "i love", "i prefer", "i enjoy", "i hate", "i dislike", "i don't like"],
        "goal": ["i want to", "my goal is", "i plan to", "i'm trying to", "i wish"],
        "habit": ["i usually", "i always", "every day", "every morning", "i often", "i tend to"],
    }
    for memory_type, triggers in keywords.items():
        if any(trigger in msg_lower for trigger in triggers):
            save_memory(user_id, user_msg, memory_type)
            break


def chat(user_id: str, user_message: str) -> str:
    memories = search_memories(user_id, user_message)
    system_prompt = SYSTEM_TEMPLATE.format(memories=_format_memories(memories))
    history = _get_recent_history(user_id)

    messages = [SystemMessage(content=system_prompt)] + history + [HumanMessage(content=user_message)]

    llm = get_llm()
    response = llm.invoke(messages)
    ai_reply = response.content

    _save_turn(user_id, user_message, ai_reply)
    _auto_extract_memory(user_id, user_message)

    return ai_reply
