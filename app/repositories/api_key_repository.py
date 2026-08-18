from typing import Optional

from sqlalchemy.orm import Session

from app.models.api_key import ApiKey


class ApiKeyRepository:

    def __init__(self, db: Session):
        self.db = db

    # -----------------------------------------
    # Create
    # -----------------------------------------

    def create(self, **kwargs):

        api_key = ApiKey(**kwargs)

        self.db.add(api_key)
        self.db.commit()
        self.db.refresh(api_key)

        return api_key

    # -----------------------------------------
    # Get All
    # -----------------------------------------

    def get_all(self):

        return (
            self.db.query(ApiKey)
            .order_by(ApiKey.created_at.desc())
            .all()
        )

    # -----------------------------------------
    # Get By ID
    # -----------------------------------------

    def get_by_id(
        self,
        api_key_id: int,
    ) -> Optional[ApiKey]:

        return (
            self.db.query(ApiKey)
            .filter(ApiKey.id == api_key_id)
            .first()
        )

    # -----------------------------------------
    # Get Active
    # -----------------------------------------

    def get_active(self):

        return (
            self.db.query(ApiKey)
            .filter(ApiKey.is_active == True)
            .all()
        )

    # -----------------------------------------
    # Get By Provider
    # -----------------------------------------

    def get_by_provider(
        self,
        provider: str,
    ):

        return (
            self.db.query(ApiKey)
            .filter(ApiKey.provider == provider)
            .all()
        )

    # -----------------------------------------
    # Update
    # -----------------------------------------

    def update(
        self,
        api_key: ApiKey,
        **kwargs,
    ):

        for key, value in kwargs.items():
            setattr(api_key, key, value)

        self.db.commit()
        self.db.refresh(api_key)

        return api_key

    # -----------------------------------------
    # Delete
    # -----------------------------------------

    def delete(
        self,
        api_key: ApiKey,
    ):

        self.db.delete(api_key)
        self.db.commit()

    # -----------------------------------------
    # Statistics
    # -----------------------------------------

    def count(self):

        return self.db.query(ApiKey).count()

    def count_active(self):

        return (
            self.db.query(ApiKey)
            .filter(ApiKey.is_active == True)
            .count()
        )

    def count_inactive(self):

        return (
            self.db.query(ApiKey)
            .filter(ApiKey.is_active == False)
            .count()
        )