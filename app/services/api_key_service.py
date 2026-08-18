from typing import Optional

from app.repositories.api_key_repository import ApiKeyRepository


class ApiKeyService:

    def __init__(self, db):
        self.repository = ApiKeyRepository(db)

    # -----------------------------------------
    # Create API Key
    # -----------------------------------------

    def create_api_key(
        self,
        provider: str,
        name: str,
        api_key: str,
        default_model: Optional[str] = None,
    ):

        return self.repository.create(
            provider=provider,
            name=name,
            api_key=api_key,
            default_model=default_model,
            is_active=True,
        )

    # -----------------------------------------
    # Get All
    # -----------------------------------------

    def get_all(self):

        return self.repository.get_all()

    # -----------------------------------------
    # Get One
    # -----------------------------------------

    def get(
        self,
        api_key_id: int,
    ):

        return self.repository.get_by_id(api_key_id)

    # -----------------------------------------
    # Active Keys
    # -----------------------------------------

    def active_keys(self):

        return self.repository.get_active()

    # -----------------------------------------
    # Provider Keys
    # -----------------------------------------

    def provider_keys(
        self,
        provider: str,
    ):

        return self.repository.get_by_provider(provider)

    # -----------------------------------------
    # Update
    # -----------------------------------------

    def update(
        self,
        api_key_id: int,
        **kwargs,
    ):

        api_key = self.repository.get_by_id(api_key_id)

        if not api_key:
            return None

        return self.repository.update(
            api_key,
            **kwargs,
        )

    # -----------------------------------------
    # Delete
    # -----------------------------------------

    def delete(
        self,
        api_key_id: int,
    ):

        api_key = self.repository.get_by_id(api_key_id)

        if not api_key:
            return False

        self.repository.delete(api_key)

        return True

    # -----------------------------------------
    # Dashboard Statistics
    # -----------------------------------------

    def dashboard_stats(self):

        return {
            "total": self.repository.count(),
            "active": self.repository.count_active(),
            "inactive": self.repository.count_inactive(),
        }