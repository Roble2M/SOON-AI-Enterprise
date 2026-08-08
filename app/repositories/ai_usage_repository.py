from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.ai_usage import AIUsage


class AIUsageRepository:

    def __init__(self, db: Session):
        self.db = db

    # -----------------------------------------
    # Create
    # -----------------------------------------

    def create(self, **kwargs):

        usage = AIUsage(**kwargs)

        self.db.add(usage)
        self.db.commit()
        self.db.refresh(usage)

        return usage

    # -----------------------------------------
    # List
    # -----------------------------------------

    def get_all(self):

        return (
            self.db.query(AIUsage)
            .order_by(AIUsage.created_at.desc())
            .all()
        )

    # -----------------------------------------
    # Today
    # -----------------------------------------

    def today(self):

        return (
            self.db.query(AIUsage)
            .filter(
                func.date(AIUsage.created_at) == date.today()
            )
            .all()
        )

    # -----------------------------------------
    # Dashboard Statistics
    # -----------------------------------------

    def statistics(self):

        total_requests = (
            self.db.query(func.count(AIUsage.id))
            .scalar()
            or 0
        )

        total_tokens = (
            self.db.query(func.sum(AIUsage.total_tokens))
            .scalar()
            or 0
        )

        total_cost = (
            self.db.query(func.sum(AIUsage.estimated_cost))
            .scalar()
            or 0
        )

        average_latency = (
            self.db.query(func.avg(AIUsage.latency))
            .scalar()
            or 0
        )

        return {
            "requests": total_requests,
            "tokens": total_tokens,
            "cost": round(float(total_cost), 6),
            "latency": round(float(average_latency), 3),
        }

    # -----------------------------------------
    # Provider Statistics
    # -----------------------------------------

    def provider_statistics(self):

        rows = (
            self.db.query(
                AIUsage.provider,
                func.count(AIUsage.id),
            )
            .group_by(AIUsage.provider)
            .all()
        )

        return [
            {
                "provider": provider,
                "requests": requests,
            }
            for provider, requests in rows
        ]

    # -----------------------------------------
    # Model Statistics
    # -----------------------------------------

    def model_statistics(self):

        rows = (
            self.db.query(
                AIUsage.model,
                func.count(AIUsage.id),
            )
            .group_by(AIUsage.model)
            .all()
        )

        return [
            {
                "model": model,
                "requests": requests,
            }
            for model, requests in rows
        ]

    # -----------------------------------------
    # Daily Statistics
    # -----------------------------------------

    def daily_statistics(self):

        rows = (
            self.db.query(
                func.date(AIUsage.created_at).label("date"),
                func.count(AIUsage.id).label("requests"),
            )
            .group_by(func.date(AIUsage.created_at))
            .order_by(func.date(AIUsage.created_at))
            .all()
        )

        return [
            {
                "date": str(row.date),
                "requests": row.requests,
            }
            for row in rows
        ]

    # -----------------------------------------
    # Monthly Statistics
    # -----------------------------------------

    def monthly_statistics(self):

        rows = (
            self.db.query(
                func.strftime(
                    "%Y-%m",
                    AIUsage.created_at,
                ).label("month"),
                func.count(AIUsage.id).label("requests"),
            )
            .group_by(
                func.strftime(
                    "%Y-%m",
                    AIUsage.created_at,
                )
            )
            .order_by(
                func.strftime(
                    "%Y-%m",
                    AIUsage.created_at,
                )
            )
            .all()
        )

        return [
            {
                "month": row.month,
                "requests": row.requests,
            }
            for row in rows
        ]

    # -----------------------------------------
    # Cost Statistics
    # -----------------------------------------

    def cost_statistics(self):

        rows = (
            self.db.query(
                func.date(AIUsage.created_at).label("date"),
                func.sum(AIUsage.estimated_cost).label("cost"),
            )
            .group_by(func.date(AIUsage.created_at))
            .order_by(func.date(AIUsage.created_at))
            .all()
        )

        return [
            {
                "date": str(row.date),
                "cost": float(row.cost or 0),
            }
            for row in rows
        ]

    # -----------------------------------------
    # Token Statistics
    # -----------------------------------------

    def token_statistics(self):

        rows = (
            self.db.query(
                func.date(AIUsage.created_at).label("date"),
                func.sum(AIUsage.total_tokens).label("tokens"),
            )
            .group_by(func.date(AIUsage.created_at))
            .order_by(func.date(AIUsage.created_at))
            .all()
        )

        return [
            {
                "date": str(row.date),
                "tokens": int(row.tokens or 0),
            }
            for row in rows
        ]

    # -----------------------------------------
    # Latency Statistics
    # -----------------------------------------

    def latency_statistics(self):

        rows = (
            self.db.query(
                func.date(AIUsage.created_at).label("date"),
                func.avg(AIUsage.latency).label("latency"),
            )
            .group_by(func.date(AIUsage.created_at))
            .order_by(func.date(AIUsage.created_at))
            .all()
        )

        return [
            {
                "date": str(row.date),
                "latency": round(float(row.latency or 0), 3),
            }
            for row in rows
        ]