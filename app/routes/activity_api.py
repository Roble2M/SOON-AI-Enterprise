from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query

from app.auth.dependencies import get_current_user
from app.routes.dependencies import require_login
from app.database.session import SessionLocal
from app.repositories.activity_repository import ActivityRepository


router = APIRouter(
    prefix="/api/dashboard",
    tags=["Dashboard Activity"],
)


# -------------------------------------------------
# Database Dependency
# -------------------------------------------------

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# -------------------------------------------------
# Recent Activities
# -------------------------------------------------

@router.get("/activity")
def recent_activities(
    limit: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    user=Depends(require_login),
    current_user=Depends(get_current_user),
    db=Depends(get_db),
):
    repository = ActivityRepository(db)

    activities = repository.get_recent_activities(
        limit=limit
    )

    return {
        "success": True,
        "count": len(activities),
        "activities": [
            {
                "id": activity.id,
                "activity_type": activity.activity_type,
                "title": activity.title,
                "description": activity.description,
                "user_id": activity.user_id,
                "username": activity.username,
                "entity_type": activity.entity_type,
                "entity_id": activity.entity_id,
                "status": activity.status,
                "created_at": (
                    activity.created_at.isoformat()
                    if activity.created_at
                    else None
                ),
            }
            for activity in activities
        ],
    }


# -------------------------------------------------
# Activity By ID
# -------------------------------------------------

@router.get("/activity/{activity_id}")
def get_activity(
    activity_id: int,
    user=Depends(require_login),
    current_user=Depends(get_current_user),
    db=Depends(get_db),
):
    repository = ActivityRepository(db)

    activity = repository.get_activity(
        activity_id
    )

    if not activity:
        raise HTTPException(
            status_code=404,
            detail="Activity not found",
        )

    return {
        "success": True,
        "activity": {
            "id": activity.id,
            "activity_type": activity.activity_type,
            "title": activity.title,
            "description": activity.description,
            "user_id": activity.user_id,
            "username": activity.username,
            "entity_type": activity.entity_type,
            "entity_id": activity.entity_id,
            "status": activity.status,
            "created_at": (
                activity.created_at.isoformat()
                if activity.created_at
                else None
            ),
        },
    }


# -------------------------------------------------
# Activities By Type
# -------------------------------------------------

@router.get("/activity/type/{activity_type}")
def activities_by_type(
    activity_type: str,
    limit: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    user=Depends(require_login),
    current_user=Depends(get_current_user),
    db=Depends(get_db),
):
    repository = ActivityRepository(db)

    activities = repository.get_activities_by_type(
        activity_type=activity_type,
        limit=limit,
    )

    return {
        "success": True,
        "activity_type": activity_type,
        "count": len(activities),
        "activities": [
            {
                "id": activity.id,
                "activity_type": activity.activity_type,
                "title": activity.title,
                "description": activity.description,
                "user_id": activity.user_id,
                "username": activity.username,
                "entity_type": activity.entity_type,
                "entity_id": activity.entity_id,
                "status": activity.status,
                "created_at": (
                    activity.created_at.isoformat()
                    if activity.created_at
                    else None
                ),
            }
            for activity in activities
        ],
    }


# -------------------------------------------------
# Activities By User
# -------------------------------------------------

@router.get("/activity/user/{user_id}")
def activities_by_user(
    user_id: int,
    limit: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    user=Depends(require_login),
    current_user=Depends(get_current_user),
    db=Depends(get_db),
):
    repository = ActivityRepository(db)

    activities = repository.get_activities_by_user(
        user_id=user_id,
        limit=limit,
    )

    return {
        "success": True,
        "user_id": user_id,
        "count": len(activities),
        "activities": [
            {
                "id": activity.id,
                "activity_type": activity.activity_type,
                "title": activity.title,
                "description": activity.description,
                "user_id": activity.user_id,
                "username": activity.username,
                "entity_type": activity.entity_type,
                "entity_id": activity.entity_id,
                "status": activity.status,
                "created_at": (
                    activity.created_at.isoformat()
                    if activity.created_at
                    else None
                ),
            }
            for activity in activities
        ],
    }


# -------------------------------------------------
# Activity Statistics
# -------------------------------------------------

@router.get("/activity/stats")
def activity_stats(
    user=Depends(require_login),
    current_user=Depends(get_current_user),
    db=Depends(get_db),
):
    repository = ActivityRepository(db)

    total = repository.count_activities()

    return {
        "success": True,
        "total_activities": total,
    }