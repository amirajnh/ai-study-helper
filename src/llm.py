"""
Small wrapper around the local Ollama models.

All AI calls in the project go through this file, so switching to another
model only needs a change here.

Before running: install Ollama and run
    ollama pull llama3.2
    ollama pull nomic-embed-text
"""

import ollama

CHAT_MODEL = "llama3.2"
EMBED_MODEL = "nomic-embed-text"


def ask_llm(prompt: str, system: str | None = None, json_mode: bool = False) -> str:
    """Send a prompt to the local chat model and return its answer as text.

    json_mode=True forces the model to answer with valid JSON.
    """
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    response = ollama.chat(
        model=CHAT_MODEL,
        messages=messages,
        format="json" if json_mode else None,
        options={"temperature": 0.2},  # low = more factual, less creative
    )
    return response["message"]["content"]


def embed(texts: list[str]) -> list[list[float]]:
    """Turn each text into an embedding vector (a list of numbers)."""
    if not texts:
        return []
    response = ollama.embed(model=EMBED_MODEL, input=texts)
    return response["embeddings"]
