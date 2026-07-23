from typing import Generic, TypeVar

from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """
    Base repository for all database operations.
    """

    def __init__(
        self,
        db: Session,
        model: type[ModelType],
    ):
        self.db = db
        self.model = model

    def get_by_id(self, item_id: str):
        return self.db.get(
            self.model,
            item_id,
        )

    def list(self):
        return (
            self.db.query(self.model)
            .all()
        )

    def create(self, **kwargs):
        item = self.model(**kwargs)

        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)

        return item

    def update(self, item):
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)

        return item

    def delete(self, item):
        self.db.delete(item)
        self.db.commit()

    def count(self):
        return (
            self.db.query(self.model)
            .count()
        )