import sqlite3

conn = sqlite3.connect("data/soon_ai.db")

rows = conn.execute("""
SELECT
    document_id,
    chunk_index,
    LENGTH(content)
FROM document_chunks
ORDER BY id DESC
LIMIT 20
""").fetchall()

print("=" * 60)

for row in rows:
    print(row)

print("=" * 60)