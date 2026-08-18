from typing import Optional

from app.services.activity_service import activity_service


class NetworkActivityService:

    # -------------------------------------------------
    # Log Network Activity
    # -------------------------------------------------

    def log(
        self,
        action: str,
        title: str,
        description: Optional[str] = None,
        user_id: Optional[int] = None,
        username: Optional[str] = None,
        entity_type: Optional[str] = None,
        entity_id: Optional[int] = None,
        status: str = "success",
    ):
        return activity_service.log(
            activity_type="network",
            title=title,
            description=description,
            user_id=user_id,
            username=username,
            entity_type=entity_type,
            entity_id=entity_id,
            status=status,
        )


# -------------------------------------------------
# Global Instance
# -------------------------------------------------

network_activity_service = NetworkActivityService()