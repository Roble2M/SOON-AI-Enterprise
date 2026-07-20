from app.repositories.user_repository import UserRepository


class UserService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def get_by_email(self, email: str):
        return self.repository.get_by_email(email)

    def get_by_id(self, user_id: str):
        return self.repository.get_by_id(user_id)

    def list_users(
        self,
        page: int = 1,
        page_size: int = 20,
    ):
        skip = (page - 1) * page_size

        return self.repository.list_users(
            skip=skip,
            limit=page_size,
        )

    def create_user(self, **kwargs):
        return self.repository.create(**kwargs)

    def update_user(self, user):
        return self.repository.update(user)

    def delete_user(self, user_id: str):
        user = self.repository.get_by_id(user_id)

        if user is None:
            return False

        self.repository.delete(user)
        return True