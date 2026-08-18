from typing import Optional

from sqlalchemy.orm import Session

from app.models.permission import Permission


class PermissionRepository:

    def __init__(self, db: Session):
        self.db = db

    # -----------------------------
    # Create
    # -----------------------------

    def create(
        self,
        name: str,
        module: str,
        description: Optional[str] = None,
    ):

        permission = Permission(
            name=name,
            module=module,
            description=description,
        )

        self.db.add(permission)
        self.db.commit()
        self.db.refresh(permission)

        return permission

    # -----------------------------
    # Get
    # -----------------------------

    def get(
        self,
        permission_id: int,
    ):

        return (
            self.db.query(Permission)
            .filter(
                Permission.id == permission_id
            )
            .first()
        )

    # -----------------------------
    # Get By Name
    # -----------------------------

    def get_by_name(
        self,
        name: str,
    ):

        return (
            self.db.query(Permission)
            .filter(
                Permission.name == name
            )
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
            self.db.query(Permission)
            .order_by(
                Permission.module.asc(),
                Permission.name.asc(),
            )
            .offset(skip)
            .limit(limit)
            .all()
        )

    # -----------------------------
    # Search
    # -----------------------------

    def search(
        self,
        keyword: str,
    ):

        return (
            self.db.query(Permission)
            .filter(
                Permission.name.ilike(f"%{keyword}%")
            )
            .all()
        )

    # -----------------------------
    # Count
    # -----------------------------

    def count(self):

        return (
            self.db.query(Permission)
            .count()
        )

    # -----------------------------
    # Update
    # -----------------------------

    def update(
        self,
        permission: Permission,
        **kwargs,
    ):

        for key, value in kwargs.items():

            setattr(permission, key, value)

        self.db.commit()

        self.db.refresh(permission)

        return permission

    # -----------------------------
    # Delete
    # -----------------------------

    def delete(
        self,
        permission: Permission,
    ):

        self.db.delete(permission)

        self.db.commit()