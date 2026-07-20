import fitz


def extract_pdf_text(file_path: str) -> str:
    """
    Extract text from a PDF document.
    """

    document = fitz.open(file_path)

    pages = []

    try:
        for page in document:
            pages.append(page.get_text())

    finally:
        document.close()

    return "\n".join(pages)