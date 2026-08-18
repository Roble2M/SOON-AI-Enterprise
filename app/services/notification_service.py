from app.repositories.notification_repository import NotificationRepository


class NotificationService:

    def __init__(self, db):
        self.repository = NotificationRepository(db)

    # -------------------------------------------------
    # Create Notification
    # -------------------------------------------------

    def create_notification(
        self,
        title: str,
        message: str,
        notification_type: str = "info",
        user_id: int | None = None,
    ):

        return self.repository.create_notification(
            title=title,
            message=message,
            notification_type=notification_type,
            user_id=user_id,
        )

    # -------------------------------------------------
    # Recent Notifications
    # -------------------------------------------------

    def get_recent_notifications(
        self,
        limit: int = 10,
    ):

        return self.repository.get_recent_notifications(
            limit=limit
        )

    # -------------------------------------------------
    # Unread Notifications
    # -------------------------------------------------

    def get_unread_notifications(self):

        return self.repository.get_unread_notifications()

    # -------------------------------------------------
    # Count Unread
    # -------------------------------------------------

    def count_unread(self):

        return self.repository.count_unread()

    # -------------------------------------------------
    # Mark as Read
    # -------------------------------------------------

    def mark_as_read(
        self,
        notification_id: int,
    ):

        return self.repository.mark_as_read(
            notification_id
        )

    # -------------------------------------------------
    # Mark All as Read
    # -------------------------------------------------

    def mark_all_as_read(self):

        return self.repository.mark_all_as_read()

    # -------------------------------------------------
    # Delete Notification
    # -------------------------------------------------

    def delete_notification(
        self,
        notification_id: int,
    ):

        return self.repository.delete_notification(
            notification_id
        )