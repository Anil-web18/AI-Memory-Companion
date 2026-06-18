from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "gemini")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "models/embedding-001")
    DB_PATH: str = os.getenv("DB_PATH", "data/memory.db")
    FAISS_INDEX_PATH: str = os.getenv("FAISS_INDEX_PATH", "data/faiss_index")
    MEMORY_DECAY_DAYS: int = int(os.getenv("MEMORY_DECAY_DAYS", 30))
    MAX_MEMORY_RESULTS: int = int(os.getenv("MAX_MEMORY_RESULTS", 5))

config = Config()
