from sqlalchemy.orm import Session

from app.models.user import User


def seed_database(db: Session):
    """
    Create a default development user if one doesn't already exist.
    """

    user = db.query(User).filter_by(email="admin@soon.so").first()

    if user:
        return user

    user = User(
        full_name="Roble Mohamed",
        email="admin@soon.so",
        password_hash="development-password",
        role="Administrator",
        is_active=True,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user