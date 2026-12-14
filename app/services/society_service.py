from app.repositories.society_repository import SocietyRepository
from app.schemas.society_schema import SocietyCreate
from sqlalchemy.orm import Session
from app.models.society_model import Society

class SocietyService:
    def __init__(self,db: Session):
        self.db = db
        self.repository  = SocietyRepository(self.db)

    def create_society(
        self,
        request: SocietyCreate
    ) -> Society:
       
        return self.repository.create(
            name=request.name,
            address=request.address
        )
    
    def get_society_by_id(
            self,
            id: SocietyCreate
        )-> Society:
            return self.repository.get_by_Id(id=id)
        
        
    def get_all_societies(
    self,
    session
    ):
        return self.repository.get_all(session)
