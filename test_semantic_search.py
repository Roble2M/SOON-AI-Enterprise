from app.database.session import SessionLocal
from app.services.ai.semantic_search_service import (
    semantic_search_service,
)

db = SessionLocal()

results = semantic_search_service.search(
    question="What is this quotation about?",
    limit=3,
)

print("=" * 60)
print("Semantic Search")
print("=" * 60)

for item in results:
    print(item)
    print()

db.close()