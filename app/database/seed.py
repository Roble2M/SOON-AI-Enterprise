from sqlalchemy.orm import Session

from app.models.user import User
from app.utils.security import hash_password


def seed_database(db: Session):
    """
    Create a default development user if one doesn't already exist.
    """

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

        db.commit()
        db.refresh(user)

        return user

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

    return user