from app.services.ai.knowledge_base import KnowledgeBaseService


class SearchService:

    def __init__(self, db):
        self.db = db
        self.knowledge = KnowledgeBaseService(db)

    def search(self, query: str):

        query = query.lower().strip()

        results = []

        for document in self.knowledge.load_all():

            text = document["text"].lower()

            name = document["name"].lower()

            if query in text or query in name:
                results.append(document)

        return results


search_service = SearchService