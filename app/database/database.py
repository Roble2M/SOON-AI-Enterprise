from pathlib import Path

from sqlalchemy import create_engine

from app.config import settings

# Ensure the database directory exists
db_path = Path("data")
db_path.mkdir(parents=True, exist_ok=True)

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={
        "check_same_thread": False
    },
)