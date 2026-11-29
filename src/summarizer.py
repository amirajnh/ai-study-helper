"""
Step 2: Summaries

Summarize lecture text with the local LLM. Long lectures are split into
blocks, each block is summarized, and then the partial summaries are
combined ("map-reduce" summarization).
"""

from .llm import ask_llm

MAX_CHARS = 6000  # roughly what a small local model handles well in one request

SYSTEM_PROMPT = (
    "You are a helpful study assistant for university students. "
    "You explain lecture content clearly and accurately. "
    "Only use information from the text you are given."
)


def group_pages(pages: list[str], max_chars: int = MAX_CHARS) -> list[str]:
    """Group page texts into blocks of at most max_chars characters."""
    blocks: list[str] = []
    current = ""
    for page in pages:
        if not page.strip():
            continue
        # A single very long page is cut into several pieces.
        for start in range(0, len(page), max_chars):
            piece = page[start:start + max_chars]
            if current and len(current) + len(piece) + 2 > max_chars:
                blocks.append(current)
                current = ""
            current = f"{current}\n\n{piece}" if current else piece
    if current:
        blocks.append(current)
    return blocks


def summarize(text: str, language: str = "English") -> str:
    """Return a short bullet-point summary of one block of lecture text."""
    prompt = (
        f"Summarize the following lecture text in {language}.\n"
        "Use 5 to 8 short bullet points with the most important concepts "
        "and definitions. Do not add information that is not in the text.\n\n"
        f"Lecture text:\n{text}"
    )
    return ask_llm(prompt, system=SYSTEM_PROMPT)


def summarize_lecture(pages: list[str], language: str = "English") -> str:
    """Summarize a whole lecture (list of page texts)."""
    blocks = group_pages(pages)
    if not blocks:
        return "No text found in this PDF. Is it a scanned document?"
    if len(blocks) == 1:
        return summarize(blocks[0], language)

    partial = [summarize(block, language) for block in blocks]
    prompt = (
        f"Here are summaries of different parts of one lecture. Combine them "
        f"into one clear summary in {language} with a short title and 8 to 12 "
        "bullet points. Remove repetitions.\n\n" + "\n\n---\n\n".join(partial)
    )
    return ask_llm(prompt, system=SYSTEM_PROMPT)
