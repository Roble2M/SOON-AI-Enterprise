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

    def create(
        self,
        **kwargs,
    ):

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
    # Statistics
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
            "cost": round(total_cost, 6),
            "latency": round(average_latency, 3),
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
                "requests": count,
            }
            for provider, count in rows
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
                "requests": count,
            }
            for model, count in rows
        ]

       # -----------------------------------------
    # Daily Statistics (Last 7 Days)
    # -----------------------------------------

    def daily_statistics(self):

        rows = (
            self.db.query(
                func.date(AIUsage.created_at).label("day"),
                func.count(AIUsage.id).label("requests"),
            )
            .group_by(func.date(AIUsage.created_at))
            .order_by(func.date(AIUsage.created_at))
            .limit(7)
            .all()
        )

        return [
            {
                "date": str(day),
                "requests": requests,
            }
            for day, requests in rows
        ]

    # -----------------------------------------
    # Monthly Statistics
    # -----------------------------------------

    def monthly_statistics(self):

        rows = (
            self.db.query(
                func.strftime("%Y-%m", AIUsage.created_at).label("month"),
                func.count(AIUsage.id).label("requests"),
            )
            .group_by(func.strftime("%Y-%m", AIUsage.created_at))
            .order_by(func.strftime("%Y-%m", AIUsage.created_at))
            .all()
        )

        return [
            {
                "month": month,
                "requests": requests,
            }
            for month, requests in rows
        ]

    # -----------------------------------------
    # Cost Statistics
    # -----------------------------------------

    def cost_statistics(self):

        rows = (
            self.db.query(
                func.date(AIUsage.created_at).label("day"),
                func.sum(AIUsage.estimated_cost).label("cost"),
            )
            .group_by(func.date(AIUsage.created_at))
            .order_by(func.date(AIUsage.created_at))
            .all()
        )

        return [
            {
                "date": str(day),
                "cost": float(cost or 0),
            }
            for day, cost in rows
        ]

    # -----------------------------------------
    # Token Statistics
    # -----------------------------------------

    def token_statistics(self):

        rows = (
            self.db.query(
                func.date(AIUsage.created_at).label("day"),
                func.sum(AIUsage.total_tokens).label("tokens"),
            )
            .group_by(func.date(AIUsage.created_at))
            .order_by(func.date(AIUsage.created_at))
            .all()
        )

        return [
            {
                "date": str(day),
                "tokens": int(tokens or 0),
            }
            for day, tokens in rows
        ]