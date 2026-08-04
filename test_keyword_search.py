from app.database.session import SessionLocal
from app.services.ai.keyword_search_service import KeywordSearchService

db = SessionLocal()

service = KeywordSearchService(db)

results = service.search("fiber")

print("=" * 60)
print("Keyword Search")
print("=" * 60)

for item in results:
    print(item)

db.close()