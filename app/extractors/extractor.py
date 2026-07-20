from pathlib import Path

from app.extractors.docx import extract_docx_text
from app.extractors.image import extract_image_text
from app.extractors.pdf import extract_pdf_text


def extract_text(file_path: str) -> str:
    """
    Automatically choose the correct extractor.
    """

    suffix = Path(file_path).suffix.lower()

    if suffix == ".pdf":
        return extract_pdf_text(file_path)

    if suffix == ".docx":
        return extract_docx_text(file_path)

    if suffix in [
        ".png",
        ".jpg",
        ".jpeg",
    ]:
        return extract_image_text(file_path)

    raise ValueError(
        f"Unsupported file type: {suffix}"
    )