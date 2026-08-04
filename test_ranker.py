from app.services.ai.ranking_service import ranking_service

results = [
    {
        "chunk_id": 1,
        "score": 0.82,
        "type": "semantic",
    },
    {
        "chunk_id": 2,
        "score": 1.00,
        "type": "keyword",
    },
    {
        "chunk_id": 3,
        "score": 0.91,
        "type": "semantic",
    },
]

ranked = ranking_service.rank(results)

print("=" * 60)
print("Ranking Engine")
print("=" * 60)

for item in ranked:
    print(item)