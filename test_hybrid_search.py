from app.database.session import SessionLocal
from app.services.ai.hybrid_search_service import HybridSearchService

db = SessionLocal()

service = HybridSearchService(db)

results = service.search(
    question="fiber quotation",
    limit=5,
)

print("=" * 60)
print("Hybrid Search")
print("=" * 60)

for item in results:
    print(item)
    print()

db.close()