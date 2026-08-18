from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.auth.dependencies import get_current_user
from app.routes.dependencies import require_login
from app.services.network_device_service import (
    network_device_service,
)
from app.services.network_interface_service import (
    network_interface_service,
)
from app.services.network_link_service import (
    network_link_service,
)
from app.services.network_alert_service import (
    network_alert_service,
)

router = APIRouter(
    prefix="/api/network",
    tags=["Network"],
)


# -------------------------------------------------
# Request Schema
# -------------------------------------------------

class DeviceCreate(BaseModel):

    name: str
    hostname: str | None = None
    ip_address: str
    vendor: str | None = None
    model: str | None = None
    device_type: str = "other"
    location: str | None = None
    status: str = "unknown"
    monitoring_enabled: bool = False


class InterfaceCreate(BaseModel):

    device_id: int
    name: str
    description: str | None = None
    interface_type: str | None = None
    status: str = "unknown"
    rx_rate: float = 0
    tx_rate: float = 0
    last_seen: str | None = None


class LinkCreate(BaseModel):

    source_device_id: int
    destination_device_id: int
    link_type: str = "other"
    capacity: float | None = None
    status: str = "unknown"
    description: str | None = None

class AlertCreate(BaseModel):

    device_id: int | None = None
    interface_id: int | None = None
    severity: str = "info"
    title: str
    message: str | None = None
    status: str = "open"

# -------------------------------------------------
# List Devices
# -------------------------------------------------

@router.get("/devices")
def get_devices(
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_device_service.get_all_devices()


# -------------------------------------------------
# Get Device
# -------------------------------------------------

@router.get("/devices/{device_id}")
def get_device(
    device_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    device = network_device_service.get_device(device_id)

    if not device:
        raise HTTPException(
            status_code=404,
            detail="Network device not found",
        )

    return device


# -------------------------------------------------
# Create Device
# -------------------------------------------------

@router.post("/devices")
def create_device(
    data: DeviceCreate,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    try:

        device = network_device_service.create_device(
            name=data.name,
            hostname=data.hostname,
            ip_address=data.ip_address,
            vendor=data.vendor,
            model=data.model,
            device_type=data.device_type,
            location=data.location,
            status=data.status,
            monitoring_enabled=data.monitoring_enabled,
        )

        return {
            "success": True,
            "message": "Network device created successfully",
            "device": device,
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Update Device
# -------------------------------------------------

@router.put("/devices/{device_id}")
def update_device(
    device_id: int,
    data: DeviceCreate,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    device = network_device_service.update_device(
        device_id=device_id,
        name=data.name,
        hostname=data.hostname,
        ip_address=data.ip_address,
        vendor=data.vendor,
        model=data.model,
        device_type=data.device_type,
        location=data.location,
        status=data.status,
        monitoring_enabled=data.monitoring_enabled,
    )

    if not device:

        raise HTTPException(
            status_code=404,
            detail="Network device not found",
        )

    return {
        "success": True,
        "message": "Network device updated successfully",
        "device": device,
    }


# -------------------------------------------------
# Delete Device
# -------------------------------------------------

@router.delete("/devices/{device_id}")
def delete_device(
    device_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    deleted = network_device_service.delete_device(
        device_id
    )

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Network device not found",
        )

    return {
        "success": True,
        "message": "Network device deleted successfully",
    }


# -------------------------------------------------
# Search Devices
# -------------------------------------------------

@router.get("/devices/search")
def search_devices(
    q: str,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_device_service.search_devices(q)


# -------------------------------------------------
# Devices by Status
# -------------------------------------------------

@router.get("/devices/status/{status}")
def devices_by_status(
    status: str,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_device_service.get_devices_by_status(
        status
    )

# =================================================
# Network Interfaces
# =================================================


# -------------------------------------------------
# List Interfaces
# -------------------------------------------------

@router.get("/interfaces")
def get_interfaces(
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_interface_service.get_all_interfaces()


# -------------------------------------------------
# Get Interface
# -------------------------------------------------

@router.get("/interfaces/{interface_id}")
def get_interface(
    interface_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    interface = network_interface_service.get_interface(
        interface_id
    )

    if not interface:
        raise HTTPException(
            status_code=404,
            detail="Network interface not found",
        )

    return interface


# -------------------------------------------------
# Create Interface
# -------------------------------------------------

@router.post("/interfaces")
def create_interface(
    data: InterfaceCreate,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    try:

        interface = (
            network_interface_service.create_interface(
                device_id=data.device_id,
                name=data.name,
                description=data.description,
                interface_type=data.interface_type,
                status=data.status,
                rx_rate=data.rx_rate,
                tx_rate=data.tx_rate,
            )
        )

        return {
            "success": True,
            "message": (
                "Network interface created successfully"
            ),
            "interface": interface,
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Update Interface
# -------------------------------------------------

@router.put("/interfaces/{interface_id}")
def update_interface(
    interface_id: int,
    data: InterfaceCreate,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    try:

        interface = (
            network_interface_service.update_interface(
                interface_id=interface_id,
                device_id=data.device_id,
                name=data.name,
                description=data.description,
                interface_type=data.interface_type,
                status=data.status,
                rx_rate=data.rx_rate,
                tx_rate=data.tx_rate,
            )
        )

        if not interface:

            raise HTTPException(
                status_code=404,
                detail="Network interface not found",
            )

        return {
            "success": True,
            "message": (
                "Network interface updated successfully"
            ),
            "interface": interface,
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Delete Interface
# -------------------------------------------------

@router.delete("/interfaces/{interface_id}")
def delete_interface(
    interface_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    deleted = (
        network_interface_service.delete_interface(
            interface_id
        )
    )

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Network interface not found",
        )

    return {
        "success": True,
        "message": (
            "Network interface deleted successfully"
        ),
    }


# -------------------------------------------------
# Interfaces by Device
# -------------------------------------------------

@router.get("/devices/{device_id}/interfaces")
def get_device_interfaces(
    device_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    interfaces = (
        network_interface_service.get_device_interfaces(
            device_id
        )
    )

    if interfaces is None:

        raise HTTPException(
            status_code=404,
            detail="Network device not found",
        )

    return interfaces


# -------------------------------------------------
# Search Interfaces
# -------------------------------------------------

@router.get("/interfaces/search")
def search_interfaces(
    q: str,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_interface_service.search_interfaces(q)


# -------------------------------------------------
# Interfaces by Status
# -------------------------------------------------

@router.get("/interfaces/status/{status}")
def interfaces_by_status(
    status: str,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return (
        network_interface_service
        .get_interfaces_by_status(status)
    )

# -------------------------------------------------
# List Links
# -------------------------------------------------

@router.get("/links")
def get_links(
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_link_service.get_all_links()


# -------------------------------------------------
# Get Link
# -------------------------------------------------

@router.get("/links/{link_id}")
def get_link(
    link_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    link = network_link_service.get_link(link_id)

    if not link:

        raise HTTPException(
            status_code=404,
            detail="Network link not found",
        )

    return link


# -------------------------------------------------
# Create Link
# -------------------------------------------------

@router.post("/links")
def create_link(
    data: LinkCreate,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    try:

        link = network_link_service.create_link(
            source_device_id=data.source_device_id,
            destination_device_id=data.destination_device_id,
            link_type=data.link_type,
            capacity=data.capacity,
            status=data.status,
            description=data.description,
        )

        return {
            "success": True,
            "message": "Network link created successfully",
            "link": link,
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Update Link
# -------------------------------------------------

@router.put("/links/{link_id}")
def update_link(
    link_id: int,
    data: LinkCreate,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    try:

        link = network_link_service.update_link(
            link_id=link_id,
            source_device_id=data.source_device_id,
            destination_device_id=data.destination_device_id,
            link_type=data.link_type,
            capacity=data.capacity,
            status=data.status,
            description=data.description,
        )

        if not link:

            raise HTTPException(
                status_code=404,
                detail="Network link not found",
            )

        return {
            "success": True,
            "message": "Network link updated successfully",
            "link": link,
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Delete Link
# -------------------------------------------------

@router.delete("/links/{link_id}")
def delete_link(
    link_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    deleted = network_link_service.delete_link(
        link_id
    )

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Network link not found",
        )

    return {
        "success": True,
        "message": "Network link deleted successfully",
    }

# -------------------------------------------------
# List Alerts
# -------------------------------------------------

@router.get("/alerts")
def get_alerts(
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_alert_service.get_all_alerts()


# -------------------------------------------------
# Get Alert
# -------------------------------------------------

@router.get("/alerts/{alert_id}")
def get_alert(
    alert_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    alert = network_alert_service.get_alert(alert_id)

    if not alert:

        raise HTTPException(
            status_code=404,
            detail="Network alert not found",
        )

    return alert


# -------------------------------------------------
# Create Alert
# -------------------------------------------------

@router.post("/alerts")
def create_alert(
    data: AlertCreate,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    try:

        alert = network_alert_service.create_alert(
            title=data.title,
            message=data.message,
            severity=data.severity,
            status=data.status,
            device_id=data.device_id,
            interface_id=data.interface_id,
        )

        return {
            "success": True,
            "message": "Network alert created successfully",
            "alert": alert,
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Update Alert
# -------------------------------------------------

@router.put("/alerts/{alert_id}")
def update_alert(
    alert_id: int,
    data: AlertCreate,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    try:

        alert = network_alert_service.update_alert(
            alert_id=alert_id,
            title=data.title,
            message=data.message,
            severity=data.severity,
            status=data.status,
            device_id=data.device_id,
            interface_id=data.interface_id,
        )

        if not alert:

            raise HTTPException(
                status_code=404,
                detail="Network alert not found",
            )

        return {
            "success": True,
            "message": "Network alert updated successfully",
            "alert": alert,
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


# -------------------------------------------------
# Resolve Alert
# -------------------------------------------------

@router.post("/alerts/{alert_id}/resolve")
def resolve_alert(
    alert_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    alert = network_alert_service.resolve_alert(alert_id)

    if not alert:

        raise HTTPException(
            status_code=404,
            detail="Network alert not found",
        )

    return {
        "success": True,
        "message": "Network alert resolved successfully",
        "alert": alert,
    }


# -------------------------------------------------
# Delete Alert
# -------------------------------------------------

@router.delete("/alerts/{alert_id}")
def delete_alert(
    alert_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    deleted = network_alert_service.delete_alert(
        alert_id
    )

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Network alert not found",
        )

    return {
        "success": True,
        "message": "Network alert deleted successfully",
    }


# -------------------------------------------------
# Alerts by Status
# -------------------------------------------------

@router.get("/alerts/status/{status}")
def alerts_by_status(
    status: str,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_alert_service.get_alerts_by_status(
        status
    )


# -------------------------------------------------
# Alerts by Severity
# -------------------------------------------------

@router.get("/alerts/severity/{severity}")
def alerts_by_severity(
    severity: str,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
):

    return network_alert_service.get_alerts_by_severity(
        severity
    )