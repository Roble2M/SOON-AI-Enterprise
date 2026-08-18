from app.database.session import SessionLocal
from app.models.network_link import NetworkLink
from app.services.network_activity_service import (
    network_activity_service,
)


class NetworkLinkService:

    # -------------------------------------------------
    # List Links
    # -------------------------------------------------

    def get_all_links(self):

        db = SessionLocal()

        try:

            return (
                db.query(NetworkLink)
                .order_by(NetworkLink.created_at.desc())
                .all()
            )

        finally:

            db.close()

    # -------------------------------------------------
    # Get Link
    # -------------------------------------------------

    def get_link(self, link_id: int):

        db = SessionLocal()

        try:

            return (
                db.query(NetworkLink)
                .filter(
                    NetworkLink.id == link_id
                )
                .first()
            )

        finally:

            db.close()

    # -------------------------------------------------
    # Create Link
    # -------------------------------------------------

    def create_link(
        self,
        source_device_id: int,
        destination_device_id: int,
        link_type: str = "other",
        capacity: float | None = None,
        status: str = "unknown",
        description: str | None = None,
    ):

        db = SessionLocal()

        try:

            link = NetworkLink(
                source_device_id=source_device_id,
                destination_device_id=destination_device_id,
                link_type=link_type,
                capacity=capacity,
                status=status,
                description=description,
            )

            db.add(link)
            db.commit()
            db.refresh(link)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="create",
                title=(
                    f"Created network link: "
                    f"{source_device_id} → "
                    f"{destination_device_id}"
                ),
                description=(
                    f"Network link created between "
                    f"device {source_device_id} and "
                    f"device {destination_device_id}."
                ),
                entity_type="network_link",
                entity_id=link.id,
                status="success",
            )

            return link

        finally:

            db.close()

    # -------------------------------------------------
    # Update Link
    # -------------------------------------------------

    def update_link(
        self,
        link_id: int,
        source_device_id: int,
        destination_device_id: int,
        link_type: str = "other",
        capacity: float | None = None,
        status: str = "unknown",
        description: str | None = None,
    ):

        db = SessionLocal()

        try:

            link = (
                db.query(NetworkLink)
                .filter(
                    NetworkLink.id == link_id
                )
                .first()
            )

            if not link:
                return None

            link.source_device_id = source_device_id
            link.destination_device_id = destination_device_id
            link.link_type = link_type
            link.capacity = capacity
            link.status = status
            link.description = description

            db.commit()
            db.refresh(link)

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="update",
                title=(
                    f"Updated network link: "
                    f"{source_device_id} → "
                    f"{destination_device_id}"
                ),
                description=(
                    f"Network link between device "
                    f"{source_device_id} and device "
                    f"{destination_device_id} was updated."
                ),
                entity_type="network_link",
                entity_id=link.id,
                status="success",
            )

            return link

        finally:

            db.close()

    # -------------------------------------------------
    # Delete Link
    # -------------------------------------------------

    def delete_link(self, link_id: int):

        db = SessionLocal()

        try:

            link = (
                db.query(NetworkLink)
                .filter(
                    NetworkLink.id == link_id
                )
                .first()
            )

            if not link:
                return False

            # -----------------------------------------
            # Save values before deletion
            # -----------------------------------------

            source_device_id = link.source_device_id
            destination_device_id = link.destination_device_id
            entity_id = link.id

            db.delete(link)
            db.commit()

            # -----------------------------------------
            # Activity Log
            # -----------------------------------------

            network_activity_service.log(
                action="delete",
                title=(
                    f"Deleted network link: "
                    f"{source_device_id} → "
                    f"{destination_device_id}"
                ),
                description=(
                    f"Network link between device "
                    f"{source_device_id} and device "
                    f"{destination_device_id} was deleted."
                ),
                entity_type="network_link",
                entity_id=entity_id,
                status="success",
            )

            return True

        finally:

            db.close()


network_link_service = NetworkLinkService()