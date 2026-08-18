import sqlite3
from pathlib import Path

db = Path("data/soon_ai.db")

con = sqlite3.connect(db)
c = con.cursor()

print("Checking security_events schema...")
print("=" * 60)

columns = {
    row[1]
    for row in c.execute("PRAGMA table_info(security_events)").fetchall()
}

print("Existing columns:")
for column in sorted(columns):
    print("  -", column)

migrations = [
    (
        "resolved_by",
        "ALTER TABLE security_events ADD COLUMN resolved_by VARCHAR(255)"
    ),
    (
        "resolution",
        "ALTER TABLE security_events ADD COLUMN resolution TEXT"
    ),
    (
        "updated_at",
        "ALTER TABLE security_events ADD COLUMN updated_at DATETIME"
    ),
]

for column_name, sql in migrations:
    if column_name not in columns:
        print(f"Adding missing column: {column_name}")
        c.execute(sql)
    else:
        print(f"Already exists: {column_name}")

# Existing records should have updated_at equal to created_at.
c.execute("""
    UPDATE security_events
    SET updated_at = created_at
    WHERE updated_at IS NULL
""")

updated_rows = c.rowcount

con.commit()

print()
print("Updated rows:", updated_rows)
print()
print("Final security_events schema:")
print("=" * 60)

for row in c.execute("PRAGMA table_info(security_events)"):
    print(row)

con.close()

print()
print("Migration completed successfully.")
