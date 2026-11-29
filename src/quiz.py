"""
Step 3: Quiz generator

Create quiz questions from lecture text, returned as structured JSON.
"""

import json

from summarizer import ask_llm  # reuse the local LLM helper


def generate_quiz(text: str, num_questions: int = 5) -> list[dict]:
    """Return a list of quiz questions like:

    [
        {
            "question": "What is a deadlock?",
            "options": ["A", "B", "C", "D"],
            "answer": "B",
            "explanation": "..."
        },
        ...
    ]
    """
    # TODO: write a prompt that asks the LLM to answer ONLY with JSON
    # TODO: call ask_llm(prompt)
    # TODO: parse the answer with json.loads(...)
    # TODO: handle errors if the JSON is invalid (small local models make mistakes!)
    pass
