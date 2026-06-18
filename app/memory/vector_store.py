import os
from langchain_community.vectorstores import FAISS
from langchain.schema import Document
from app.memory.embeddings import get_embedding_model
from app.core.config import config


def _index_path(user_id: str) -> str:
    return os.path.join(config.FAISS_INDEX_PATH, user_id)


def load_or_create_store(user_id: str) -> FAISS:
    embeddings = get_embedding_model()
    path = _index_path(user_id)
    if os.path.exists(path):
        return FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)
    store = FAISS.from_documents([Document(page_content="init", metadata={"init": True})], embeddings)
    os.makedirs(path, exist_ok=True)
    store.save_local(path)
    return store


def add_to_store(user_id: str, text: str, metadata: dict) -> None:
    store = load_or_create_store(user_id)
    store.add_documents([Document(page_content=text, metadata=metadata)])
    store.save_local(_index_path(user_id))


def search_store(user_id: str, query: str, k: int = None) -> list[Document]:
    k = k or config.MAX_MEMORY_RESULTS
    store = load_or_create_store(user_id)
    results = store.similarity_search(query, k=k)
    return [r for r in results if not r.metadata.get("init")]
