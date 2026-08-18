from typing import Generic
from typing import TypeVar

ModelType = TypeVar("ModelType")


class BaseService(Generic[ModelType]):
    """
    Enterprise Base Service
    """

    def __init__(self, repository):
        self.repository = repository

    # ----------------------------
    # Read
    # ----------------------------

    def get_by_id(self, item_id: str):
        return self.repository.get_by_id(item_id)

    def list(self):
        return self.repository.list()

    def paginate(
        self,
        skip: int = 0,
        limit: int = 20,
    ):
        return self.repository.paginate(skip, limit)

    def count(self):
        return self.repository.count()

    # ----------------------------
    # Create
    # ----------------------------

    def create(self, **kwargs):
        return self.repository.create(**kwargs)

    # ----------------------------
    # Update
    # ----------------------------

    def update(self, item):
        return self.repository.update(item)

    # ----------------------------
    # Delete
    # ----------------------------

    def delete(self, item):
        return self.repository.delete(item)