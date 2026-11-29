from src import summarizer


def test_group_pages_respects_max_chars():
    blocks = summarizer.group_pages(["a" * 40, "b" * 40, "c" * 40], max_chars=90)
    assert len(blocks) == 2
    assert all(len(block) <= 90 for block in blocks)


def test_group_pages_splits_very_long_page():
    blocks = summarizer.group_pages(["x" * 250], max_chars=100)
    assert len(blocks) == 3


def test_group_pages_skips_empty_pages():
    assert summarizer.group_pages(["", "  "]) == []


def test_summarize_lecture_combines_partial_summaries(monkeypatch):
    calls = []

    def fake_llm(prompt, **kwargs):
        calls.append(prompt)
        return f"summary {len(calls)}"

    monkeypatch.setattr(summarizer, "ask_llm", fake_llm)
    result = summarizer.summarize_lecture(["a" * 5000, "b" * 5000])

    assert len(calls) == 3  # 2 partial summaries + 1 combined
    assert "summary 1" in calls[-1] and "summary 2" in calls[-1]
    assert result == "summary 3"


def test_summarize_lecture_handles_empty_pdf(monkeypatch):
    monkeypatch.setattr(summarizer, "ask_llm", lambda *a, **k: "should not be called")
    assert "No text found" in summarizer.summarize_lecture(["", ""])
