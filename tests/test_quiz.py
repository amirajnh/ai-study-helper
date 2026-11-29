import json

import pytest

from src import quiz

VALID = json.dumps({"questions": [{
    "question": "What is a deadlock?",
    "options": ["A bug", "Processes waiting forever", "A CPU", "A file"],
    "answer": "Processes waiting forever",
    "explanation": "Each process waits for a resource held by another.",
}]})


def test_parse_valid_quiz():
    questions = quiz.parse_quiz(VALID)
    assert len(questions) == 1
    assert questions[0]["answer"] == "Processes waiting forever"


def test_parse_accepts_answer_letter():
    raw = json.dumps([{"question": "Q?", "options": ["x", "y", "z"], "answer": "B"}])
    assert quiz.parse_quiz(raw)[0]["answer"] == "y"


def test_parse_skips_invalid_questions():
    raw = json.dumps({"questions": [
        {"question": "No options"},
        {"question": "Wrong answer", "options": ["a", "b"], "answer": "c"},
    ]})
    assert quiz.parse_quiz(raw) == []


def test_parse_raises_on_broken_json():
    with pytest.raises(json.JSONDecodeError):
        quiz.parse_quiz("{not json")


def test_generate_quiz_retries_after_broken_json(monkeypatch):
    answers = iter(["{broken", VALID])
    monkeypatch.setattr(quiz, "ask_llm", lambda *args, **kwargs: next(answers))
    assert len(quiz.generate_quiz("lecture text")) == 1


def test_generate_quiz_gives_up_after_retries(monkeypatch):
    monkeypatch.setattr(quiz, "ask_llm", lambda *args, **kwargs: "{broken")
    assert quiz.generate_quiz("lecture text", retries=2) == []
