from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.notification_service import NotificationService

router = APIRouter(
    prefix="/api/notifications",
    tags=["Notifications"],
)


# -------------------------------------------------
# Recent Notifications
# -------------------------------------------------

@router.get("")
def recent_notifications(
    limit: int = 10,
    db: Session = Depends(get_db),
):

    service = NotificationService(db)

    return service.get_recent_notifications(limit)


# -------------------------------------------------
# Unread Notifications
# -------------------------------------------------

@router.get("/unread")
def unread_notifications(
    db: Session = Depends(get_db),
):

    service = NotificationService(db)

    return service.get_unread_notifications()


# -------------------------------------------------
# Count
# -------------------------------------------------

@router.get("/count")
def notification_count(
    db: Session = Depends(get_db),
):

    service = NotificationService(db)

    return {
        "count": service.count_unread()
    }


# -------------------------------------------------
# Create Notification
# -------------------------------------------------

@router.post("")
def create_notification(
    payload: dict,
    db: Session = Depends(get_db),
):

    service = NotificationService(db)

    return service.create_notification(
        title=payload.get("title"),
        message=payload.get("message"),
        notification_type=payload.get(
            "notification_type",
            "info",
        ),
        user_id=payload.get("user_id"),
    )


# -------------------------------------------------
# Mark as Read
# -------------------------------------------------

@router.put("/{notification_id}/read")
def mark_as_read(
    notification_id: int,
    db: Session = Depends(get_db),
):

    service = NotificationService(db)

    return service.mark_as_read(notification_id)


# -------------------------------------------------
# Mark All
# -------------------------------------------------

@router.put("/read-all")
def mark_all_read(
    db: Session = Depends(get_db),
):

    service = NotificationService(db)

    return {
        "updated": service.mark_all_as_read()
    }


# -------------------------------------------------
# Delete
# -------------------------------------------------

@router.delete("/{notification_id}")
def delete_notification(
    notification_id: int,
    db: Session = Depends(get_db),
):

    service = NotificationService(db)

    return {
        "deleted": service.delete_notification(
            notification_id
        )
    }