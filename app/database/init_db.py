from app.database.base import Base
from app.database.database import engine

# Register all models
from app.models.user import User
from app.models.document import Document


def init_db():
    Base.metadata.create_all(bind=engine)