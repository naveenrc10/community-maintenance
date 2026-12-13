from app.repositories.society_repository import SocietyRepository
from app.schemas.society_schema import SocietyCreate

class SocietyService:
    def __init__(self):
        self.repository  = SocietyRepository()

    def create_society(
        self,
        session,
        request: SocietyCreate
    ):
        return self.repository.create(
            session=session,
            name=request.name,
            address=request.address
        )
    def get_all_societies(
    self,
    session
    ):
        return self.repository.get_all(session)
