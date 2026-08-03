from pathlib import Path

from docx import Document as DocxDocument
from pypdf import PdfReader


class DocumentLoader:

    SUPPORTED_TYPES = {
        ".txt",
        ".pdf",
        ".docx",
    }

    def load(self, storage_path: str) -> str:

        path = Path(storage_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Document not found: {storage_path}"
            )

        extension = path.suffix.lower()

        if extension not in self.SUPPORTED_TYPES:
            raise ValueError(
                f"Unsupported document type: {extension}"
            )

        if extension == ".txt":
            return self._load_txt(path)

        if extension == ".pdf":
            return self._load_pdf(path)

        if extension == ".docx":
            return self._load_docx(path)

        return ""

    # ----------------------------------

    def _load_txt(self, path: Path) -> str:

        return path.read_text(
            encoding="utf-8",
            errors="ignore",
        )

    # ----------------------------------

    def _load_pdf(self, path: Path) -> str:

        reader = PdfReader(path)

        pages = []

        for page in reader.pages:

            pages.append(
                page.extract_text() or ""
            )

        return "\n".join(pages)

    # ----------------------------------

    def _load_docx(self, path: Path) -> str:

        document = DocxDocument(path)

        paragraphs = [
            p.text
            for p in document.paragraphs
            if p.text.strip()
        ]

        return "\n".join(paragraphs)


document_loader = DocumentLoader()