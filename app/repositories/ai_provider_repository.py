from sqlalchemy.orm import Session

from app.models.ai_provider import AIProvider


class AIProviderRepository:

    def __init__(self, db: Session):
        self.db = db

    # ---------------------------------------------------------
    # Get All
    # ---------------------------------------------------------

    def get_all(self):
        return (
            self.db.query(AIProvider)
            .order_by(
                AIProvider.priority.asc(),
                AIProvider.name.asc(),
            )
            .all()
        )

    # ---------------------------------------------------------
    # Get By ID
    # ---------------------------------------------------------

    def get_by_id(self, provider_id: str):
        return (
            self.db.query(AIProvider)
            .filter(AIProvider.id == provider_id)
            .first()
        )

    # ---------------------------------------------------------
    # Get By Provider Key
    # ---------------------------------------------------------

    def get_by_provider_key(
        self,
        provider_key: str,
    ):
        return (
            self.db.query(AIProvider)
            .filter(
                AIProvider.provider_key == provider_key
            )
            .first()
        )

    # ---------------------------------------------------------
    # Get Enabled Providers
    # ---------------------------------------------------------

    def get_enabled(self):
        return (
            self.db.query(AIProvider)
            .filter(AIProvider.enabled.is_(True))
            .order_by(
                AIProvider.priority.asc(),
                AIProvider.name.asc(),
            )
            .all()
        )

    # ---------------------------------------------------------
    # Create
    # ---------------------------------------------------------

    def create(
        self,
        provider: AIProvider,
    ):
        self.db.add(provider)
        self.db.commit()
        self.db.refresh(provider)

        return provider

    # ---------------------------------------------------------
    # Update
    # ---------------------------------------------------------

    def update(
        self,
        provider: AIProvider,
    ):
        self.db.commit()
        self.db.refresh(provider)

        return provider

    # ---------------------------------------------------------
    # Delete
    # ---------------------------------------------------------

    def delete(
        self,
        provider: AIProvider,
    ):
        self.db.delete(provider)
        self.db.commit()

    # ---------------------------------------------------------
    # Enable
    # ---------------------------------------------------------

    def enable(
        self,
        provider: AIProvider,
    ):
        provider.enabled = True
        return self.update(provider)

    # ---------------------------------------------------------
    # Disable
    # ---------------------------------------------------------

    def disable(
        self,
        provider: AIProvider,
    ):
        provider.enabled = False
        return self.update(provider)