from app.database.session import SessionLocal
from app.services.ai.search_orchestrator import SearchOrchestrator

db = SessionLocal()

service = SearchOrchestrator(db)

results = service.search(
    question="fiber quotation",
    limit=5,
)

print("=" * 60)
print("Search Orchestrator")
print("=" * 60)

for item in results:
    print(item)
    print()

db.close()