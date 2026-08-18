import sqlite3

db = r"data\soon_ai.db"

con = sqlite3.connect(db)
c = con.cursor()

print("SECURITY_EVENTS DATABASE SCHEMA")
print("=" * 60)

for row in c.execute("PRAGMA table_info(security_events)"):
    print(row)

con.close()
