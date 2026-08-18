from typing import Generic, TypeVar

from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """
    Enterprise Base Repository
    """

    def __init__(
        self,
        db: Session,
        model: type[ModelType],
    ):
        self.db = db
        self.model = model

    # ----------------------------------
    # Queries
    # ----------------------------------

    def get_by_id(self, item_id: str):

        return self.db.get(
            self.model,
            item_id,
        )

    def get_first(self):

        return (
            self.db.query(self.model)
            .first()
        )

    def list(self):

        return (
            self.db.query(self.model)
            .all()
        )

    def paginate(
        self,
        skip: int = 0,
        limit: int = 20,
    ):

        query = self.db.query(self.model)

        total = query.count()

        items = (
            query.offset(skip)
            .limit(limit)
            .all()
        )

        return items, total

    def count(self):

        return (
            self.db.query(self.model)
            .count()
        )

    def exists(self, item_id: str):

        return (
            self.get_by_id(item_id)
            is not None
        )

    # ----------------------------------
    # Create
    # ----------------------------------

    def create(self, **kwargs):

        item = self.model(**kwargs)

        self.db.add(item)

        self.db.commit()

        self.db.refresh(item)

        return item

    def bulk_create(self, items):

        self.db.add_all(items)

        self.db.commit()

        return items

    # ----------------------------------
    # Update
    # ----------------------------------

    def update(self, item):

        self.db.add(item)

        self.db.commit()

        self.db.refresh(item)

        return item

    # ----------------------------------
    # Delete
    # ----------------------------------

    def delete(self, item):

        self.db.delete(item)

        self.db.commit()

    # ----------------------------------
    # Session Helpers
    # ----------------------------------

    def flush(self):

        self.db.flush()

    def refresh(self, item):

        self.db.refresh(item)

    def commit(self):

        self.db.commit()

    def rollback(self):

        self.db.rollback()