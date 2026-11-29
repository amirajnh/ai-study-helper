"""
Steps 4 + 5: Embeddings and Q&A chat (RAG)

RAG = Retrieval-Augmented Generation:
1. Split the lecture into small, overlapping chunks (keeping the page number)
2. Turn each chunk into an embedding (a vector of numbers)
3. For a question, find the chunks with the most similar vectors
4. Give only those chunks to the LLM and let it answer, citing pages
"""

import numpy as np

from .llm import ask_llm, embed


def split_into_chunks(pages: list[str], chunk_size: int = 800,
                      overlap: int = 150) -> list[dict]:
    """Split page texts into overlapping chunks: [{"text": "...", "page": 3}, ...]

    The overlap makes sure a sentence cut at a chunk border still appears
    complete in one of the two chunks.
    """
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks = []
    for page_number, text in enumerate(pages, start=1):
        start = 0
        while start < len(text):
            piece = text[start:start + chunk_size].strip()
            if piece:
                chunks.append({"text": piece, "page": page_number})
            if start + chunk_size >= len(text):
                break
            start += chunk_size - overlap
    return chunks


def build_index(chunks: list[dict]) -> np.ndarray:
    """Embed all chunks once and return them as a matrix (one row per chunk)."""
    return np.array(embed([chunk["text"] for chunk in chunks]), dtype=float)


def cosine_similarity(query: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """Cosine similarity between one vector and every row of a matrix."""
    query_norm = np.linalg.norm(query)
    row_norms = np.linalg.norm(matrix, axis=1)
    denominator = row_norms * query_norm
    denominator[denominator == 0] = 1e-10  # avoid division by zero
    return matrix @ query / denominator


def find_relevant_chunks(question: str, chunks: list[dict], index: np.ndarray,
                         top_k: int = 3) -> list[dict]:
    """Return the top_k chunks most similar to the question (best first)."""
    if not chunks:
        return []
    query = np.array(embed([question])[0], dtype=float)
    scores = cosine_similarity(query, index)
    best = np.argsort(scores)[::-1][:top_k]
    return [{**chunks[i], "score": float(scores[i])} for i in best]


def answer_question(question: str, relevant_chunks: list[dict],
                    language: str = "English") -> str:
    """Answer the question using ONLY the relevant chunks, citing page numbers."""
    context = "\n\n".join(f"[Page {c['page']}]\n{c['text']}" for c in relevant_chunks)
    prompt = (
        f"Answer the question in {language} using ONLY the lecture excerpts below. "
        "Mention the page numbers you used, like (page 3). If the answer is not "
        "in the excerpts, say that the lecture does not cover it.\n\n"
        f"Lecture excerpts:\n{context}\n\nQuestion: {question}"
    )
    return ask_llm(prompt)
