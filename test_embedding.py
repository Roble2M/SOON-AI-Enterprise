from app.services.ai.embedding_service import embedding_service

vector = embedding_service.create_embedding(
    "SOON AI Enterprise"
)

print(type(vector))
print(len(vector))
print(vector[:10])