from typing import Optional

from sqlalchemy.orm import Session

from app.models.activity import Activity


class ActivityRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # Create Activity
    # -------------------------------------------------

    def create_activity(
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

        activity = Activity(
            activity_type=activity_type,
            title=title,
            description=description,
            user_id=user_id,
            username=username,
            entity_type=entity_type,
            entity_id=entity_id,
            status=status,
        )

        self.db.add(activity)
        self.db.commit()
        self.db.refresh(activity)

        return activity

    # -------------------------------------------------
    # Recent Activities
    # -------------------------------------------------

    def get_recent_activities(
        self,
        limit: int = 20,
    ):

        return (
            self.db.query(Activity)
            .order_by(
                Activity.created_at.desc()
            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Get Activity By ID
    # -------------------------------------------------

    def get_activity(
        self,
        activity_id: int,
    ):

        return (
            self.db.query(Activity)
            .filter(
                Activity.id == activity_id
            )
            .first()
        )

    # -------------------------------------------------
    # Count Activities
    # -------------------------------------------------

    def count_activities(self):

        return (
            self.db.query(Activity)
            .count()
        )

    # -------------------------------------------------
    # Activities By Type
    # -------------------------------------------------

    def get_activities_by_type(
        self,
        activity_type: str,
        limit: int = 20,
    ):

        return (
            self.db.query(Activity)
            .filter(
                Activity.activity_type == activity_type
            )
            .order_by(
                Activity.created_at.desc()
            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Activities By User
    # -------------------------------------------------

    def get_activities_by_user(
        self,
        user_id: int,
        limit: int = 20,
    ):

        return (
            self.db.query(Activity)
            .filter(
                Activity.user_id == user_id
            )
            .order_by(
                Activity.created_at.desc()
            )
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Delete Activity
    # -------------------------------------------------

    def delete_activity(
        self,
        activity_id: int,
    ):

        activity = self.get_activity(activity_id)

        if not activity:
            return False

        self.db.delete(activity)
        self.db.commit()

        return True

    # -------------------------------------------------
    # Clear Old Activities
    # -------------------------------------------------

    def delete_old_activities(
        self,
        limit: int = 1000,
    ):

        activities = (
            self.db.query(Activity)
            .order_by(
                Activity.created_at.asc()
            )
            .limit(limit)
            .all()
        )

        if not activities:
            return 0

        count = len(activities)

        for activity in activities:
            self.db.delete(activity)

        self.db.commit()

        return count