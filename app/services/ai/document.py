from pathlib import Path

from docx import Document as DocxDocument
from pypdf import PdfReader


class DocumentService:

    def extract_text(self, file_path: str) -> str:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(file_path)

        suffix = path.suffix.lower()

        if suffix == ".txt":
            return path.read_text(
                encoding="utf-8"
            )

        if suffix == ".pdf":
            return self._extract_pdf(path)

        if suffix == ".docx":
            return self._extract_docx(path)

        raise NotImplementedError(
            f"Unsupported file type: {suffix}"
        )

    def _extract_pdf(self, path: Path) -> str:

        reader = PdfReader(path)

        pages = []

        for page in reader.pages:

            text = page.extract_text()

            if text:
                pages.append(text)

        return "\n".join(pages)

    def _extract_docx(self, path: Path) -> str:

        doc = DocxDocument(path)

        paragraphs = []

        for paragraph in doc.paragraphs:

            if paragraph.text.strip():

                paragraphs.append(paragraph.text)

        return "\n".join(paragraphs)


document_service = DocumentService()