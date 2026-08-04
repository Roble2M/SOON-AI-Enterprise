from app.database.session import SessionLocal
from app.services.ai.search_service import SearchService

db = SessionLocal()

search = SearchService(db)

results = search.search("invoice")

print("=" * 60)
print("SOON AI Search")
print("=" * 60)
print(f"Results: {len(results)}")
print()

for doc in results:
    print(f'{doc["id"]} - {doc["name"]}')