"""Shared Groq client configuration."""

import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


load_dotenv()


def get_groq_api_key() -> str:
    """Return a configured Groq key or raise a safe, actionable error."""
    api_key = (os.getenv("GROQ_API_KEY") or "").strip()
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not configured. Add it to .env locally or "
            "Streamlit Cloud → Settings → Secrets when deployed."
        )
    return api_key


def get_llm(*, temperature: float = 0.3) -> ChatGroq:
    return ChatGroq(
        model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        groq_api_key=get_groq_api_key(),
        temperature=temperature,
    )
