import sqlite3

conn = sqlite3.connect("data/soon_ai.db")

print("Tables:")
for row in conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
):
    print(row[0])