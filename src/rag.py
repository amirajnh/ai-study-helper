"""
Steps 4 + 5: Embeddings and Q&A chat (RAG)

RAG = Retrieval-Augmented Generation:
1. Split the lecture into small chunks
2. Turn each chunk into an embedding (a vector of numbers)
3. For a question, find the most similar chunks
4. Give only those chunks to the LLM and let it answer

Before running: ollama pull nomic-embed-text
"""

import numpy as np
import ollama

from summarizer import ask_llm

EMBED_MODEL = "nomic-embed-text"  # local embedding model


def split_into_chunks(pages: list[str], chunk_size: int = 500) -> list[dict]:
    """Split page texts into chunks of about chunk_size characters.

    Keep the page number so answers can show their source:
    [{"text": "...", "page": 3}, ...]
    """
    # TODO
    pass


def embed(texts: list[str]) -> list[list[float]]:
    """Return one embedding vector per text."""
    # TODO: use ollama.embed(model=EMBED_MODEL, input=texts)
    #       and return the "embeddings" from the result
    pass


def find_relevant_chunks(question: str, chunks: list[dict], top_k: int = 3) -> list[dict]:
    """Return the top_k chunks most similar to the question.

    Tip: cosine similarity between the question embedding
    and each chunk embedding (numpy helps here).
    """
    # TODO
    pass


def answer_question(question: str, chunks: list[dict]) -> str:
    """Answer the question using ONLY the relevant chunks, with page numbers."""
    # TODO: build a prompt with the relevant chunks, then call ask_llm(prompt)
    pass
