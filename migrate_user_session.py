import sqlite3
from pathlib import Path

db = Path("data/soon_ai.db")

con = sqlite3.connect(db)
c = con.cursor()

print("USER_SESSIONS MIGRATION")
print("=" * 60)

columns = {
    row[1]
    for row in c.execute("PRAGMA table_info(user_sessions)").fetchall()
}

print("Existing columns:")
for column in sorted(columns):
    print("  -", column)

migrations = [
    (
        "username",
        "ALTER TABLE user_sessions ADD COLUMN username VARCHAR(255)"
    ),
    (
        "device",
        "ALTER TABLE user_sessions ADD COLUMN device VARCHAR(255)"
    ),
    (
        "location",
        "ALTER TABLE user_sessions ADD COLUMN location VARCHAR(255)"
    ),
    (
        "expires_at",
        "ALTER TABLE user_sessions ADD COLUMN expires_at DATETIME"
    ),
    (
        "updated_at",
        "ALTER TABLE user_sessions ADD COLUMN updated_at DATETIME"
    ),
]

print()
print("Applying migrations...")
print("-" * 60)

for column_name, sql in migrations:
    if column_name not in columns:
        print(f"Adding missing column: {column_name}")
        c.execute(sql)
    else:
        print(f"Already exists: {column_name}")

# Existing records should have updated_at equal to created_at.
c.execute("""
    UPDATE user_sessions
    SET updated_at = created_at
    WHERE updated_at IS NULL
""")

updated_rows = c.rowcount

con.commit()

print()
print("Updated rows:", updated_rows)

print()
print("FINAL USER_SESSIONS SCHEMA")
print("=" * 60)

for row in c.execute("PRAGMA table_info(user_sessions)"):
    print(row)

con.close()

print()
print("Migration completed successfully.")
