import pypdf
from pathlib import Path


def parse_resume_from_pdf(pdf_path: str) -> str:
    path = Path(pdf_path)
    if not path.exists():
        raise FileNotFoundError(f"Resume file not found: {pdf_path}")

    text = ""
    with open(pdf_path, "rb") as f:
        reader = pypdf.PdfReader(f)
        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"

    return text.strip()


def parse_resume_from_text(text: str) -> str:
    return text.strip()