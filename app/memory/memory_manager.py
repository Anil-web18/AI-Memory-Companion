from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.core.database import Memory, SessionLocal
from app.memory.vector_store import add_to_store, search_store
from app.core.config import config

MEMORY_TYPES = ["fact", "preference", "goal", "habit"]


def save_memory(user_id: str, content: str, memory_type: str = "fact") -> Memory:
    db: Session = SessionLocal()
    try:
        memory = Memory(user_id=user_id, memory_type=memory_type, content=content)
        db.add(memory)
        db.commit()
        db.refresh(memory)
        add_to_store(user_id, content, {"memory_id": memory.id, "type": memory_type})
        return memory
    finally:
        db.close()


def search_memories(user_id: str, query: str) -> list[dict]:
    docs = search_store(user_id, query)
    db: Session = SessionLocal()
    results = []
    try:
        for doc in docs:
            memory_id = doc.metadata.get("memory_id")
            memory = db.query(Memory).filter(Memory.id == memory_id).first()
            if memory:
                memory.last_accessed = datetime.utcnow()
                db.commit()
                results.append({
                    "id": memory.id,
                    "type": memory.memory_type,
                    "content": memory.content,
                    "relevance_score": memory.relevance_score,
                    "created_at": memory.created_at,
                })
    finally:
        db.close()
    return results


def apply_memory_decay(user_id: str) -> None:
    db: Session = SessionLocal()
    try:
        cutoff = datetime.utcnow() - timedelta(days=config.MEMORY_DECAY_DAYS)
        memories = db.query(Memory).filter(
            Memory.user_id == user_id,
            Memory.last_accessed < cutoff
        ).all()
        for m in memories:
            m.relevance_score = max(0.0, m.relevance_score - 0.1)
        db.commit()
    finally:
        db.close()


def get_all_memories(user_id: str) -> list[Memory]:
    db: Session = SessionLocal()
    try:
        return db.query(Memory).filter(Memory.user_id == user_id).order_by(Memory.created_at.desc()).all()
    finally:
        db.close()


def delete_memory(memory_id: int, user_id: str) -> bool:
    db: Session = SessionLocal()
    try:
        memory = db.query(Memory).filter(Memory.id == memory_id, Memory.user_id == user_id).first()
        if memory:
            db.delete(memory)
            db.commit()
            return True
        return False
    finally:
        db.close()
