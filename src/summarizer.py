"""
Step 2: Summaries

Send lecture text to a LOCAL LLM (via Ollama) and get a short summary back.
No API key needed: the model runs on your own computer.

Before running: install Ollama and run  ollama pull llama3.2
"""

import ollama

MODEL = "llama3.2"  # small, fast model. Try others later (e.g. "mistral")


def ask_llm(prompt: str) -> str:
    """Send a prompt to the local model and return its answer."""
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"]


def summarize(text: str, language: str = "English") -> str:
    """Return a short summary of the given lecture text."""
    # TODO: write a prompt that asks for a summary (e.g. 5 bullet points)
    # TODO: call ask_llm(prompt) and return the answer
    pass


def summarize_lecture(pages: list[str]) -> str:
    """Summarize a whole lecture (list of page texts).

    Tip: long lectures may be too big for one request.
    Split them into chunks of a few pages, summarize each chunk,
    then summarize the summaries.
    """
    # TODO
    pass
