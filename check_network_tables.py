import sqlite3

db = r"data\soon_ai.db"

con = sqlite3.connect(db)
c = con.cursor()

print("SOON AI DATABASE TABLES")
print("=" * 70)

for row in c.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    ORDER BY name
"""):
    print(row[0])

con.close()
