from app.repositories.system_setting_repository import (
    SystemSettingRepository,
)


class SystemSettingService:

    def __init__(
        self,
        repository: SystemSettingRepository,
    ):
        self.repository = repository

    # ----------------------------------------
    # List
    # ----------------------------------------

    def list_settings(self):
        return self.repository.get_all()

    # ----------------------------------------
    # Get
    # ----------------------------------------

    def get_setting(self, key: str):
        return self.repository.get_by_key(key)

    # ----------------------------------------
    # Save
    # ----------------------------------------

    def save_setting(
        self,
        key: str,
        value: str,
    ):

        setting = self.repository.get_by_key(key)

        if setting is None:

            category = "application"

            return self.repository.create(
                category,
                key,
                value,
            )

        return self.repository.update(
            setting,
            value,
        )

    # ----------------------------------------
    # Delete
    # ----------------------------------------

    def delete_setting(self, key: str):

        setting = self.repository.get_by_key(key)

        if setting is None:
            return False

        self.repository.delete(setting)

        return True