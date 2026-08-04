from pathlib import Path

import chromadb


DB_PATH = Path("data/chroma")


class VectorStore:

    def __init__(self):

        DB_PATH.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.client = chromadb.PersistentClient(
            path=str(DB_PATH)
        )

        self.collection = self.client.get_or_create_collection(
            name="documents"
        )

    def add_chunk(
        self,
        chunk_id: int,
        text: str,
        embedding: list[float],
        document_id: int,
    ):

        self.collection.add(
            ids=[str(chunk_id)],
            documents=[text],
            embeddings=[embedding],
            metadatas=[
                {
                    "document_id": document_id,
                }
            ],
        )

    def search(
        self,
        embedding: list[float],
        limit: int = 5,
        document_id: int | None = None,
    ):

        if document_id is not None:

            return self.collection.query(
                query_embeddings=[embedding],
                n_results=limit,
                where={
                    "document_id": document_id,
                },
            )

        return self.collection.query(
            query_embeddings=[embedding],
            n_results=limit,
        )


vector_store = VectorStore()