from typing import Optional

from sqlalchemy.orm import Session

from app.models.notification import Notification


class NotificationRepository:

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------
    # Create Notification
    # -------------------------------------------------

    def create_notification(
        self,
        title: str,
        message: str,
        notification_type: str = "info",
        status: str = "active",
        user_id: Optional[int] = None,
        username: Optional[str] = None,
    ):

        notification = Notification(
            title=title,
            message=message,
            notification_type=notification_type,
            status=status,
            user_id=user_id,
            username=username,
        )

        self.db.add(notification)
        self.db.commit()
        self.db.refresh(notification)

        return notification

    # -------------------------------------------------
    # Get Notification
    # -------------------------------------------------

    def get_notification(
        self,
        notification_id: int,
    ):

        return (
            self.db.query(Notification)
            .filter(Notification.id == notification_id)
            .first()
        )

    # -------------------------------------------------
    # Recent Notifications
    # -------------------------------------------------

    def get_recent_notifications(
        self,
        limit: int = 20,
    ):

        return (
            self.db.query(Notification)
            .order_by(Notification.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Unread Notifications
    # -------------------------------------------------

    def get_unread_notifications(self):

        return (
            self.db.query(Notification)
            .filter(Notification.is_read == False)
            .order_by(Notification.created_at.desc())
            .all()
        )

    # -------------------------------------------------
    # Count Unread
    # -------------------------------------------------

    def count_unread(self):

        return (
            self.db.query(Notification)
            .filter(Notification.is_read == False)
            .count()
        )

    # -------------------------------------------------
    # Notifications By Type
    # -------------------------------------------------

    def get_by_type(
        self,
        notification_type: str,
        limit: int = 20,
    ):

        return (
            self.db.query(Notification)
            .filter(
                Notification.notification_type == notification_type
            )
            .order_by(Notification.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Notifications By User
    # -------------------------------------------------

    def get_by_user(
        self,
        user_id: int,
        limit: int = 20,
    ):

        return (
            self.db.query(Notification)
            .filter(Notification.user_id == user_id)
            .order_by(Notification.created_at.desc())
            .limit(limit)
            .all()
        )

    # -------------------------------------------------
    # Mark As Read
    # -------------------------------------------------

    def mark_as_read(
        self,
        notification_id: int,
    ):

        notification = self.get_notification(notification_id)

        if not notification:
            return None

        notification.is_read = True

        self.db.commit()
        self.db.refresh(notification)

        return notification

    # -------------------------------------------------
    # Mark All As Read
    # -------------------------------------------------

    def mark_all_as_read(self):

        notifications = (
            self.db.query(Notification)
            .filter(Notification.is_read == False)
            .all()
        )

        for notification in notifications:
            notification.is_read = True

        self.db.commit()

        return len(notifications)

    # -------------------------------------------------
    # Delete Notification
    # -------------------------------------------------

    def delete_notification(
        self,
        notification_id: int,
    ):

        notification = self.get_notification(notification_id)

        if not notification:
            return False

        self.db.delete(notification)
        self.db.commit()

        return True

    # -------------------------------------------------
    # Clear Notifications
    # -------------------------------------------------

    def clear_notifications(self):

        count = (
            self.db.query(Notification)
            .count()
        )

        self.db.query(Notification).delete()

        self.db.commit()

        return count