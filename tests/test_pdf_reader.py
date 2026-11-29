import io

from src.pdf_reader import clean_text, extract_text


def test_extract_text_returns_one_entry_per_page(sample_pdf):
    pages = extract_text(str(sample_pdf))
    assert isinstance(pages, list)
    assert len(pages) == 2


def test_extract_text_reads_page_content(sample_pdf):
    pages = extract_text(str(sample_pdf))
    assert "Hello page 1" in pages[0]
    assert "Deadlocks" in pages[1]


def test_extract_text_accepts_file_objects(sample_pdf):
    # Streamlit uploads are file-like objects, not paths
    pages = extract_text(io.BytesIO(sample_pdf.read_bytes()))
    assert len(pages) == 2


def test_clean_text_removes_extra_whitespace():
    assert clean_text("  Hello    world \n\n\n  second   line ") == "Hello world\nsecond line"
