from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.document import Document
from app.repositories.document_repository import DocumentRepository
from app.services.ai.chunk_service import ChunkService


class DocumentService:

    def __init__(self, db: Session):

        self.db = db
        self.repo = DocumentRepository(db)

        self.upload_dir = Path(
            "app/static/uploads/documents"
        )

        self.upload_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    # ----------------------------------------
    # Upload
    # ----------------------------------------

    async def upload(
        self,
        file: UploadFile,
    ):

        extension = Path(
            file.filename
        ).suffix.lower()

        filename = (
            f"{uuid4().hex}{extension}"
        )

        storage_path = (
            self.upload_dir / filename
        )

        content = await file.read()

        storage_path.write_bytes(content)

        document = Document(

            filename=filename,

            original_name=file.filename,

            file_type=extension.replace(".", ""),

            file_size=len(content),

            storage_path=str(storage_path),

            status="uploaded",

        )

        document = self.repo.create(document)

        ChunkService(self.db).process_document(
            document
        )

        return document

    # ----------------------------------------
    # List
    # ----------------------------------------

    def list_documents(self):

        return self.repo.get_all()

    # ----------------------------------------
    # Get
    # ----------------------------------------

    def get_document(
        self,
        document_id: int,
    ):

        return self.repo.get(document_id)

    # ----------------------------------------
    # Delete
    # ----------------------------------------

    def delete_document(
        self,
        document_id: int,
    ):

        document = self.repo.get(document_id)

        if not document:

            return None

        path = Path(
            document.storage_path
        )

        if path.exists():

            path.unlink()

        return self.repo.delete(document_id)