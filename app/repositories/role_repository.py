from typing import Optional

from sqlalchemy.orm import Session

from app.models.role import Role


class RoleRepository:

    def __init__(self, db: Session):
        self.db = db

    # -----------------------------
    # Create
    # -----------------------------

    def create(
        self,
        name: str,
        description: Optional[str] = None,
        is_system: bool = False,
    ):

        role = Role(
            name=name,
            description=description,
            is_system=is_system,
        )

        self.db.add(role)
        self.db.commit()
        self.db.refresh(role)

        return role

    # -----------------------------
    # Get By ID
    # -----------------------------

    def get(self, role_id: int):

        return (
            self.db.query(Role)
            .filter(Role.id == role_id)
            .first()
        )

    # -----------------------------
    # Get By Name
    # -----------------------------

    def get_by_name(self, name: str):

        return (
            self.db.query(Role)
            .filter(Role.name == name)
            .first()
        )

    # -----------------------------
    # List
    # -----------------------------

    def list(
        self,
        skip: int = 0,
        limit: int = 100,
    ):

        return (
            self.db.query(Role)
            .order_by(Role.name.asc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    # -----------------------------
    # Search
    # -----------------------------

    def search(self, keyword: str):

        return (
            self.db.query(Role)
            .filter(
                Role.name.ilike(f"%{keyword}%")
            )
            .all()
        )

    # -----------------------------
    # Count
    # -----------------------------

    def count(self):

        return self.db.query(Role).count()

    # -----------------------------
    # Update
    # -----------------------------

    def update(
        self,
        role: Role,
        **kwargs,
    ):

        for key, value in kwargs.items():

            setattr(role, key, value)

        self.db.commit()

        self.db.refresh(role)

        return role

    # -----------------------------
    # Delete
    # -----------------------------

    def delete(self, role: Role):

        self.db.delete(role)

        self.db.commit()