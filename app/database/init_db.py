from app.database.base import Base
from app.database.database import engine
from app.database.session import SessionLocal
from app.database.seed import seed_database

# Import all models
from app.models.chat import ChatSession, ChatMessage
from app.models.user import User
from app.models.document import Document
from app.models.system_setting import SystemSetting
from app.models.ai_provider import AIProvider
from app.models.network_device import NetworkDevice
from app.models.network_interface import NetworkInterface
from app.models.network_link import NetworkLink
from app.models.network_alert import NetworkAlert


def init_db():

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        seed_database(db)
    finally:
        db.close()