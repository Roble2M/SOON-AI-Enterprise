from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk


class ChunkRepository:

    def __init__(self, db: Session):
        self.db = db

    def create_chunks(
        self,
        document_id: int,
        chunks: list[str],
    ):

        objects = []

        for index, content in enumerate(chunks):

            objects.append(
                DocumentChunk(
                    document_id=document_id,
                    chunk_index=index,
                    content=content,
                )
            )

        self.db.add_all(objects)
        self.db.commit()

        return objects

    def get_chunks(
        self,
        document_id: int,
    ):

        return (
            self.db.query(DocumentChunk)
            .filter(
                DocumentChunk.document_id == document_id
            )
            .order_by(DocumentChunk.chunk_index)
            .all()
        )

    def delete_chunks(
        self,
        document_id: int,
    ):

        (
            self.db.query(DocumentChunk)
            .filter(
                DocumentChunk.document_id == document_id
            )
            .delete()
        )

        self.db.commit()


    def keyword_search(
        self,
        keyword: str,
        document_id: int | None = None,
        limit: int = 5,
    ):

        query = (
            self.db.query(DocumentChunk)
            .filter(
                DocumentChunk.content.like(
                    f"%{keyword}%"
                )
            )
        )

        if document_id is not None:
            query = query.filter(
                DocumentChunk.document_id == document_id
            )

        return (
            query
            .order_by(DocumentChunk.chunk_index)
            .limit(limit)
            .all()
        )