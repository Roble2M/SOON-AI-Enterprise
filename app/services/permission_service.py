from typing import Optional

from app.repositories.permission_repository import (
    PermissionRepository,
)


class PermissionService:

    def __init__(
        self,
        repository: PermissionRepository,
    ):
        self.repository = repository

    # ----------------------------------
    # Create Permission
    # ----------------------------------

    def create_permission(
        self,
        name: str,
        module: str,
        description: Optional[str] = None,
    ):

        existing = self.repository.get_by_name(name)

        if existing:

            raise ValueError(
                "Permission already exists."
            )

        return self.repository.create(
            name=name,
            module=module,
            description=description,
        )

    # ----------------------------------
    # List
    # ----------------------------------

    def get_permissions(
        self,
        skip: int = 0,
        limit: int = 100,
    ):

        return self.repository.list(skip, limit)

    # ----------------------------------
    # Get
    # ----------------------------------

    def get_permission(
        self,
        permission_id: int,
    ):

        permission = self.repository.get(permission_id)

        if not permission:

            raise ValueError(
                "Permission not found."
            )

        return permission

    # ----------------------------------
    # Search
    # ----------------------------------

    def search_permissions(
        self,
        keyword: str,
    ):

        return self.repository.search(keyword)

    # ----------------------------------
    # Count
    # ----------------------------------

    def count_permissions(self):

        return self.repository.count()

    # ----------------------------------
    # Update
    # ----------------------------------

    def update_permission(
        self,
        permission_id: int,
        **kwargs,
    ):

        permission = self.get_permission(
            permission_id
        )

        return self.repository.update(
            permission,
            **kwargs,
        )

    # ----------------------------------
    # Delete
    # ----------------------------------

    def delete_permission(
        self,
        permission_id: int,
    ):

        permission = self.get_permission(
            permission_id
        )

        self.repository.delete(permission)

        return True