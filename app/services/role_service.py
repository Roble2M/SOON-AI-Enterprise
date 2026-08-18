from typing import Optional

from app.repositories.role_repository import RoleRepository


class RoleService:

    def __init__(self, repository: RoleRepository):
        self.repository = repository

    # ----------------------------------
    # Create Role
    # ----------------------------------

    def create_role(
        self,
        name: str,
        description: Optional[str] = None,
        is_system: bool = False,
    ):

        existing = self.repository.get_by_name(name)

        if existing:
            raise ValueError("Role already exists.")

        return self.repository.create(
            name=name,
            description=description,
            is_system=is_system,
        )

    # ----------------------------------
    # List Roles
    # ----------------------------------

    def get_roles(
        self,
        skip: int = 0,
        limit: int = 100,
    ):

        return self.repository.list(skip, limit)

    # ----------------------------------
    # Get Role
    # ----------------------------------

    def get_role(
        self,
        role_id: int,
    ):

        role = self.repository.get(role_id)

        if not role:
            raise ValueError("Role not found.")

        return role

    # ----------------------------------
    # Search
    # ----------------------------------

    def search_roles(
        self,
        keyword: str,
    ):

        return self.repository.search(keyword)

    # ----------------------------------
    # Count
    # ----------------------------------

    def count_roles(self):

        return self.repository.count()

    # ----------------------------------
    # Update
    # ----------------------------------

    def update_role(
        self,
        role_id: int,
        **kwargs,
    ):

        role = self.get_role(role_id)

        if role.is_system:

            raise ValueError(
                "System roles cannot be modified."
            )

        return self.repository.update(
            role,
            **kwargs,
        )

    # ----------------------------------
    # Delete
    # ----------------------------------

    def delete_role(
        self,
        role_id: int,
    ):

        role = self.get_role(role_id)

        if role.is_system:

            raise ValueError(
                "System roles cannot be deleted."
            )

        self.repository.delete(role)

        return True