import sqlite3

db = r"data\soon_ai.db"

con = sqlite3.connect(db)
c = con.cursor()

print("USER_SESSIONS DATABASE SCHEMA")
print("=" * 60)

for row in c.execute("PRAGMA table_info(user_sessions)"):
    print(row)

con.close()
