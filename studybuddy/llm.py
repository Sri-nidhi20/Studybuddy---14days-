import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

def get_llm():
    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env")

        model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

        return ChatGroq(
            model = model,
            temperature = 0.3,
            api_key = api_key
        )

    elif provider == "ollama":
        model = os.getenv("OLLAMA_MODEL", "llama3.2")

        return ChatOllama(
            model = model,
            temerature = 0.3

        )

    else:
        raise ValueError(
            f"unsupported LLM_PROVIDER: {provider}. "
            "Choose 'groq' or 'ollama'."
        )

    