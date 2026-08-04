from sqlalchemy.orm import Session

from app.repositories.chunk_repository import ChunkRepository
from app.services.ai.document_loader import document_loader
from app.services.ai.chunker import document_chunker
from app.services.ai.embedding_service import embedding_service
from app.services.ai.vector_store import vector_store


class ChunkService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = ChunkRepository(db)

    def process_document(self, document):

        print("Processing:", document.original_name)

        text = document_loader.load(
            document.storage_path
        )

        chunks = document_chunker.chunk(text)

        self.repo.delete_chunks(
            document.id
        )

        saved_chunks = self.repo.create_chunks(
            document.id,
            chunks,
        )

        for chunk in saved_chunks:

            embedding = embedding_service.create_embedding(
                chunk.content
            )

            vector_store.add_chunk(
                chunk_id=chunk.id,
                text=chunk.content,
                embedding=embedding,
                document_id=document.id,
            )

        print(f"Saved {len(saved_chunks)} chunks.")

        return len(saved_chunks)


chunk_service = ChunkService