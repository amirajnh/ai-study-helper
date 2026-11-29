import numpy as np
import pytest

from src import rag


def test_chunks_keep_page_numbers():
    chunks = rag.split_into_chunks(["a" * 100, "b" * 100], chunk_size=60, overlap=10)
    assert {c["page"] for c in chunks} == {1, 2}
    assert all(c["text"].startswith(("a", "b")) for c in chunks)


def test_chunks_respect_size_and_overlap():
    text = "".join(str(i % 10) for i in range(250))
    chunks = rag.split_into_chunks([text], chunk_size=100, overlap=20)
    assert all(len(c["text"]) <= 100 for c in chunks)
    # the end of one chunk is repeated at the start of the next
    assert chunks[0]["text"][-20:] == chunks[1]["text"][:20]
    # nothing is lost: the last chunk ends with the end of the text
    assert text.endswith(chunks[-1]["text"])


def test_empty_pages_create_no_chunks():
    assert rag.split_into_chunks(["", "   "]) == []


def test_invalid_overlap_raises():
    with pytest.raises(ValueError):
        rag.split_into_chunks(["text"], chunk_size=10, overlap=10)


def test_cosine_similarity():
    matrix = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    scores = rag.cosine_similarity(np.array([1.0, 0.0]), matrix)
    assert scores[0] == pytest.approx(1.0)
    assert scores[1] == pytest.approx(0.0)
    assert scores[2] == pytest.approx(1 / np.sqrt(2))


def test_find_relevant_chunks_returns_most_similar_first(monkeypatch):
    # Fake embeddings so the test runs without Ollama
    fake_vectors = {"question": [1.0, 0.0]}
    monkeypatch.setattr(rag, "embed", lambda texts: [fake_vectors[t] for t in texts])

    chunks = [{"text": "cats", "page": 1}, {"text": "deadlocks", "page": 7}]
    index = np.array([[0.0, 1.0], [0.9, 0.1]])
    result = rag.find_relevant_chunks("question", chunks, index, top_k=1)

    assert len(result) == 1
    assert result[0]["page"] == 7
