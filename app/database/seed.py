import os

from dotenv import load_dotenv
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.system_setting import SystemSetting
from app.utils.security import hash_password

load_dotenv()


def seed_system_settings(db: Session):

    defaults = [
        (
            "ai_provider",
            "openai",
            "AI Provider",
        ),
        (
            "openai_api_key",
            os.getenv("OPENAI_API_KEY", ""),
            "OpenAI API Key",
        ),
        (
            "openai_model",
            "gpt-5.5",
            "OpenAI Model",
        ),
        (
            "temperature",
            "0.2",
            "Temperature",
        ),
        (
            "max_tokens",
            "4096",
            "Maximum Tokens",
        ),
    ]

    for key, value, description in defaults:

        setting = (
            db.query(SystemSetting)
            .filter(SystemSetting.key == key)
            .first()
        )

        if setting is None:

            db.add(
                SystemSetting(
                    key=key,
                    value=value,
                    description=description,
                )
            )

        else:

            setting.value = value
            setting.description = description

    db.commit()


def seed_database(db: Session):

    user = (
        db.query(User)
        .filter_by(email="admin@soon.so")
        .first()
    )

    if user:

        user.password_hash = hash_password(
            "development-password"
        )

        user.role = "Administrator"
        user.is_active = True

    else:

        user = User(
            full_name="Roble Mohamed",
            email="admin@soon.so",
            password_hash=hash_password(
                "development-password"
            ),
            role="Administrator",
            is_active=True,
        )

        db.add(user)

    db.commit()
    db.refresh(user)

    seed_system_settings(db)

    return user