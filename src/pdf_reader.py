"""
Step 1: PDF reading

Extract the text from a lecture PDF, page by page.
"""

from pypdf import PdfReader


def extract_text(pdf_path: str) -> list[str]:
    """Return a list with the text of each page of the PDF.

    Example: ["text of page 1", "text of page 2", ...]
    """
    # TODO: open the PDF with PdfReader
    # TODO: loop over reader.pages and get the text of each page
    # TODO: return the list of page texts
    pass


if __name__ == "__main__":
    # Quick test: python src/pdf_reader.py
    pages = extract_text("data/example.pdf")
    print(f"Number of pages: {len(pages)}")
    print(pages[0][:500])
