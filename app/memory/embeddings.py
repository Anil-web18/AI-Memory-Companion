from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_openai import OpenAIEmbeddings
from app.core.config import config
import os


def get_embedding_model():
    if config.LLM_PROVIDER == "gemini":
        os.environ["GOOGLE_API_KEY"] = config.GEMINI_API_KEY
        return GoogleGenerativeAIEmbeddings(model=config.EMBEDDING_MODEL)
    return OpenAIEmbeddings(
        model="text-embedding-3-small",
        openai_api_key=config.OPENAI_API_KEY
    )
