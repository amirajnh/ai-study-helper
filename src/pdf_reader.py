"""
Step 1: PDF reading

Extract the text from a lecture PDF, page by page.
"""

from typing import BinaryIO

from pypdf import PdfReader


def clean_text(text: str) -> str:
    """Remove extra spaces and empty lines from extracted PDF text."""
    lines = [" ".join(line.split()) for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def extract_text(pdf: str | BinaryIO) -> list[str]:
    """Return a list with the cleaned text of each page.

    `pdf` can be a file path or an opened file (e.g. a Streamlit upload).
    Example result: ["text of page 1", "text of page 2", ...]
    """
    reader = PdfReader(pdf)
    return [clean_text(page.extract_text() or "") for page in reader.pages]


if __name__ == "__main__":
    # Quick manual test: python -m src.pdf_reader data/example.pdf
    import sys

    path = sys.argv[1] if len(sys.argv) > 1 else "data/example.pdf"
    pages = extract_text(path)
    print(f"Number of pages: {len(pages)}")
    print(pages[0][:500] if pages else "(no text)")
