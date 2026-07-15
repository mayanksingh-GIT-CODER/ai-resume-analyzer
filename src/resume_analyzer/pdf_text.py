from io import BytesIO

from pypdf import PdfReader


def extract_pdf_text(content: bytes) -> str:
    """Extract text from an in-memory PDF without persisting the resume."""
    if not content:
        raise ValueError("The uploaded PDF is empty.")
    reader = PdfReader(BytesIO(content))
    text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    if not text:
        raise ValueError("No selectable text was found. Upload a text-based PDF.")
    return text

