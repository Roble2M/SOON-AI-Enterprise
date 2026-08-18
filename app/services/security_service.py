from app.repositories.security_repository import SecurityRepository


class SecurityService:

    def __init__(self, db):
        self.repository = SecurityRepository(db)

    def overview(self):

        return {
            "events": self.repository.count_events(),
            "status": self.repository.get_status(),
        }

    def recent_events(self):

        return self.repository.get_recent_events()

    def status(self):

        return self.repository.get_status()