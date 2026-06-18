from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from app.core.config import config
import os


def get_llm():
    if config.LLM_PROVIDER == "gemini":
        os.environ["GOOGLE_API_KEY"] = config.GEMINI_API_KEY
        return ChatGoogleGenerativeAI(
            model=config.GEMINI_MODEL,
            temperature=0.7
        )
    return ChatOpenAI(
        model=config.OPENAI_MODEL,
        openai_api_key=config.OPENAI_API_KEY,
        temperature=0.7
    )
