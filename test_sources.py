from app.database.session import SessionLocal
from app.services.ai.semantic_search_service import semantic_search_service
from app.services.ai.source_service import SourceService

db = SessionLocal()

results = semantic_search_service.search(
    "fiber quotation"
)

sources = SourceService(db).build_sources(
    results
)

print("=" * 60)

for source in sources:
    print(source)