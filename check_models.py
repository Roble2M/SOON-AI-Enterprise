from app.database.base import Base
import app.models

print("=" * 50)

for table in Base.metadata.tables.keys():
    print(table)

print("=" * 50)