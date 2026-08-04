import sqlite3

conn = sqlite3.connect("data/soon_ai.db")

rows = conn.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
ORDER BY name
""").fetchall()

print("=" * 50)

for row in rows:
    print(row[0])

print("=" * 50)