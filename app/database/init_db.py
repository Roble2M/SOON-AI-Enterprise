from app.database.base import Base
from app.database.database import engine
from app.database.session import SessionLocal
from app.database.seed import seed_database

# Import all models
from app.models.chat import ChatSession, ChatMessage
from app.models.user import User
from app.models.document import Document
from app.models.system_setting import SystemSetting


def init_db():

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        seed_database(db)
    finally:
        db.close()