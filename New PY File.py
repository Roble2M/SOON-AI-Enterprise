from app.services.ai.embedding_service import embedding_service
from app.services.ai.vector_store import vector_store

question = "What is this quotation about?"

embedding = embedding_service.create_embedding(question)

result = vector_store.search(
    embedding,
    limit=3,
)

print("=" * 60)
print("Semantic Search")
print("=" * 60)
print()

for i, doc in enumerate(result["documents"][0], start=1):
    print(f"{i}.")
    print(doc[:200])
    print()

print(result["distances"][0])