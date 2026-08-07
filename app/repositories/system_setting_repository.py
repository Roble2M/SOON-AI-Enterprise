from sqlalchemy.orm import Session

from app.models.system_setting import SystemSetting


class SystemSettingRepository:

    def __init__(self, db: Session):
        self.db = db

    # ----------------------------------------
    # Get all
    # ----------------------------------------

    def get_all(self):
        return (
            self.db.query(SystemSetting)
            .order_by(SystemSetting.key)
            .all()
        )

    # ----------------------------------------
    # Get by key
    # ----------------------------------------

    def get_by_key(self, key: str):
        return (
            self.db.query(SystemSetting)
            .filter(SystemSetting.key == key)
            .first()
        )

    # ----------------------------------------
    # Create
    # ----------------------------------------

    def create(
        self,
        category: str,
        key: str,
        value: str,
    ):

        setting = SystemSetting(
            category=category,
            key=key,
            value=value,
        )

        self.db.add(setting)
        self.db.commit()
        self.db.refresh(setting)

        return setting

    # ----------------------------------------
    # Update
    # ----------------------------------------

    def update(
        self,
        setting: SystemSetting,
        value: str,
    ):

        setting.value = value

        self.db.commit()
        self.db.refresh(setting)

        return setting

    # ----------------------------------------
    # Delete
    # ----------------------------------------

    def delete(self, setting: SystemSetting):

        self.db.delete(setting)
        self.db.commit()