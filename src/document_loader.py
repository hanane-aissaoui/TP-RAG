
from pathlib import Path
from pypdf import PdfReader
from docx import Document


def load_pdf(file_path):
    """Extract text from a PDF file."""
    reader = PdfReader(file_path)
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "text": text,
                "page": page_number,
                "source": Path(file_path).name
            })

    return pages


def load_docx(file_path):
    """Extract text from a DOCX file."""
    document = Document(file_path)
    text = "\n".join(
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    )

    if not text.strip():
        return []

    return [{
        "text": text,
        "page": None,
        "source": Path(file_path).name
    }]


def load_document(file_path):
    """Load a PDF or DOCX document."""
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".docx":
        return load_docx(file_path)

    else:
        raise ValueError("Unsupported file format")
