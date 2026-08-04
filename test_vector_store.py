from app.services.ai.embedding_service import embedding_service
from app.services.ai.vector_store import vector_store

text = "SOON AI Enterprise provides fiber optic services."

embedding = embedding_service.create_embedding(text)

vector_store.add_chunk(
    chunk_id=1,
    text=text,
    embedding=embedding,
    document_id=1,
)

result = vector_store.search(
    embedding,
)

print(result)