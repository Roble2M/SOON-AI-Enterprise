from app.database.database import engine
from app.database.base import Base

# Import all models
from app.models.user import User
from app.models.document import Document

Base.metadata.create_all(bind=engine)

print("✅ Database tables created successfully.")