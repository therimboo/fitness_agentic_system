import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
_llm_instance = None


def get_llm(model: str = "qwen/qwen3.6-27b", temperature: float = 0.3) -> ChatGroq:
    """Return a cached ChatGroq client. Reads GROQ_API_KEY from the environment."""
    global _llm_instance
    if _llm_instance is None:
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY environment variable is not set. "
                "Copy .env.example to .env and add your key."
            )
        _llm_instance = ChatGroq(model=model, temperature=temperature, api_key=api_key)
    return _llm_instance
