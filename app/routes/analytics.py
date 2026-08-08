from fastapi import APIRouter, Depends

from app.database.session import SessionLocal

from app.repositories.ai_usage_repository import (
    AIUsageRepository,
)

from app.repositories.analytics_repository import (
    AnalyticsRepository,
)

from app.services.analytics_service import (
    AnalyticsService,
)


router = APIRouter(
    prefix="/api/analytics",
    tags=["Analytics"],
)


# =====================================================
# Dependency
# =====================================================

def get_analytics_service():

    db = SessionLocal()

    try:

        ai_usage_repository = AIUsageRepository(db)

        analytics_repository = AnalyticsRepository(
            ai_usage_repository
        )

        yield AnalyticsService(
            analytics_repository
        )

    finally:

        db.close()


# =====================================================
# Overview
# =====================================================

@router.get("/overview")
def overview(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):

    return service.overview()


# =====================================================
# Providers
# =====================================================

@router.get("/providers")
def providers(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):

    return service.providers()


# =====================================================
# Models
# =====================================================

@router.get("/models")
def models(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):

    return service.models()


# =====================================================
# Today's Usage
# =====================================================

@router.get("/today")
def today(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):

    return service.today()

 # =====================================================
# Daily Statistics
# =====================================================

@router.get("/daily")
def daily(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):
    return service.daily()


# =====================================================
# Monthly Statistics
# =====================================================

@router.get("/monthly")
def monthly(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):
    return service.monthly()


# =====================================================
# Cost Statistics
# =====================================================

@router.get("/cost")
def cost(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):
    return service.cost()


# =====================================================
# Token Statistics
# =====================================================

@router.get("/tokens")
def tokens(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):
    return service.tokens()

# =====================================================
# Latency Statistics
# =====================================================

@router.get("/latency")
def latency(
    service: AnalyticsService = Depends(
        get_analytics_service
    ),
):
    return service.latency()