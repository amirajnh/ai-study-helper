"""
Step 2: Summaries

Send lecture text to an LLM and get a short, clear summary back.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads your API key from the .env file
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def summarize(text: str, language: str = "English") -> str:
    """Return a short summary of the given lecture text."""
    # TODO: write a prompt that asks for a summary (e.g. 5 bullet points)
    # TODO: call client.chat.completions.create(...) with the prompt
    # TODO: return the answer text
    pass


def summarize_lecture(pages: list[str]) -> str:
    """Summarize a whole lecture (list of page texts).

    Tip: long lectures may be too big for one request.
    Split them into chunks of a few pages, summarize each chunk,
    then summarize the summaries.
    """
    # TODO
    pass
