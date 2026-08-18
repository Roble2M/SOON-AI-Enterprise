from sqlalchemy.orm import Session

from app.repositories.dashboard_home_repository import DashboardHomeRepository


class DashboardHomeService:

    def __init__(self, db: Session):
        self.repository = DashboardHomeRepository(db)

    def dashboard(self):

        return self.repository.dashboard()