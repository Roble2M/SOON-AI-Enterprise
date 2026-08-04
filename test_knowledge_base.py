from app.database.session import SessionLocal
from app.services.ai.knowledge_base import KnowledgeBaseService

db = SessionLocal()

kb = KnowledgeBaseService(db)

documents = kb.load_all()

print("=" * 60)
print("SOON AI Knowledge Base")
print("=" * 60)

print(f"Documents Loaded: {len(documents)}")
print()

for doc in documents:
    print(doc["id"], "-", doc["name"])