"""
Step 3: Quiz generator

Create multiple-choice questions from lecture text. The model is asked for
JSON; because small local models sometimes return broken or incomplete JSON,
every answer is validated and the request is retried if needed.
"""

import json

from .llm import ask_llm

MAX_CHARS = 6000


def _normalize_answer(answer, options: list[str]) -> str | None:
    """Return the correct option text, also accepting letters like 'B'."""
    if not isinstance(answer, str):
        return None
    answer = answer.strip()
    if answer in options:
        return answer
    letter = answer.rstrip(").:").upper()
    if len(letter) == 1 and "A" <= letter <= "Z":
        index = ord(letter) - ord("A")
        if index < len(options):
            return options[index]
    return None


def parse_quiz(raw: str) -> list[dict]:
    """Parse the model's JSON answer and keep only valid questions.

    Raises json.JSONDecodeError if the text is not JSON at all.
    """
    data = json.loads(raw)
    if isinstance(data, dict):
        data = data.get("questions", [])
    if not isinstance(data, list):
        return []

    questions = []
    for item in data:
        if not isinstance(item, dict):
            continue
        options = item.get("options")
        if not item.get("question") or not isinstance(options, list) or len(options) < 2:
            continue
        options = [str(option) for option in options]
        answer = _normalize_answer(item.get("answer"), options)
        if answer is None:
            continue
        questions.append({
            "question": str(item["question"]),
            "options": options,
            "answer": answer,
            "explanation": str(item.get("explanation", "")),
        })
    return questions


def generate_quiz(text: str, num_questions: int = 5, language: str = "English",
                  retries: int = 2) -> list[dict]:
    """Return a list of quiz questions:

    [{"question": "...", "options": ["..", ".."], "answer": "..", "explanation": ".."}]
    """
    prompt = (
        f"Create {num_questions} multiple-choice exam questions in {language} "
        "about the lecture text below. Each question has exactly 4 options and "
        "exactly one correct answer.\n"
        "Answer ONLY with JSON in this format:\n"
        '{"questions": [{"question": "...", "options": ["...", "...", "...", "..."], '
        '"answer": "<the exact text of the correct option>", '
        '"explanation": "<one sentence why>"}]}\n\n'
        f"Lecture text:\n{text[:MAX_CHARS]}"
    )
    for _ in range(retries + 1):
        raw = ask_llm(prompt, json_mode=True)
        try:
            questions = parse_quiz(raw)
        except json.JSONDecodeError:
            continue  # broken JSON -> try again
        if questions:
            return questions[:num_questions]
    return []
