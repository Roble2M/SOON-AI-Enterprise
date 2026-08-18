from typing import Optional

from app.database.session import SessionLocal
from app.repositories.activity_repository import ActivityRepository


class ActivityService:

    # -------------------------------------------------
    # Log Activity
    # -------------------------------------------------

    def log(
        self,
        activity_type: str,
        title: str,
        description: Optional[str] = None,
        user_id: Optional[int] = None,
        username: Optional[str] = None,
        entity_type: Optional[str] = None,
        entity_id: Optional[int] = None,
        status: str = "success",
    ):

        db = SessionLocal()

        try:

            repository = ActivityRepository(db)

            return repository.create_activity(
                activity_type=activity_type,
                title=title,
                description=description,
                user_id=user_id,
                username=username,
                entity_type=entity_type,
                entity_id=entity_id,
                status=status,
            )

        finally:
            db.close()

    # -------------------------------------------------
    # Recent Activities
    # -------------------------------------------------

    def get_recent(
        self,
        limit: int = 20,
    ):

        db = SessionLocal()

        try:

            repository = ActivityRepository(db)

            return repository.get_recent_activities(
                limit=limit
            )

        finally:
            db.close()

    # -------------------------------------------------
    # Get Activity
    # -------------------------------------------------

    def get(
        self,
        activity_id: int,
    ):

        db = SessionLocal()

        try:

            repository = ActivityRepository(db)

            return repository.get_activity(
                activity_id
            )

        finally:
            db.close()

    # -------------------------------------------------
    # Count Activities
    # -------------------------------------------------

    def count(self):

        db = SessionLocal()

        try:

            repository = ActivityRepository(db)

            return repository.count_activities()

        finally:
            db.close()

    # -------------------------------------------------
    # Activities By Type
    # -------------------------------------------------

    def get_by_type(
        self,
        activity_type: str,
        limit: int = 20,
    ):

        db = SessionLocal()

        try:

            repository = ActivityRepository(db)

            return repository.get_activities_by_type(
                activity_type=activity_type,
                limit=limit,
            )

        finally:
            db.close()

    # -------------------------------------------------
    # Activities By User
    # -------------------------------------------------

    def get_by_user(
        self,
        user_id: int,
        limit: int = 20,
    ):

        db = SessionLocal()

        try:

            repository = ActivityRepository(db)

            return repository.get_activities_by_user(
                user_id=user_id,
                limit=limit,
            )

        finally:
            db.close()

    # -------------------------------------------------
    # Delete Activity
    # -------------------------------------------------

    def delete(
        self,
        activity_id: int,
    ):

        db = SessionLocal()

        try:

            repository = ActivityRepository(db)

            return repository.delete_activity(
                activity_id
            )

        finally:
            db.close()

    # -------------------------------------------------
    # Delete Old Activities
    # -------------------------------------------------

    def cleanup(
        self,
        limit: int = 1000,
    ):

        db = SessionLocal()

        try:

            repository = ActivityRepository(db)

            return repository.delete_old_activities(
                limit=limit
            )

        finally:
            db.close()


# -------------------------------------------------
# Global Service Instance
# -------------------------------------------------

activity_service = ActivityService()