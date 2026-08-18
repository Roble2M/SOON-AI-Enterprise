from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository[User]):

    def __init__(self, db: Session):
        super().__init__(db, User)

    def get_by_id(self, user_id: str) -> User | None:
        return (
            self.db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    def get_by_email(self, email: str) -> User | None:
        return (
            self.db.query(User)
            .filter(User.email == email)
            .first()
        )

    def get_by_role(self, role: str):
        return (
            self.db.query(User)
            .filter(User.role == role)
            .all()
        )

    def get_active_users(self):
        return (
            self.db.query(User)
            .filter(User.is_active.is_(True))
            .order_by(User.created_at.desc())
            .all()
        )

    def search(self, keyword: str):
        return (
            self.db.query(User)
            .filter(
                User.full_name.ilike(f"%{keyword}%")
                | User.email.ilike(f"%{keyword}%")
            )
            .order_by(User.created_at.desc())
            .all()
        )

    def list_users(
        self,
        skip: int = 0,
        limit: int = 20,
    ):
        query = self.db.query(User)

        total = query.count()

        users = (
            query.order_by(User.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

        return users, total