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
      
        
    def update_society(
        self,
        society_id: int,
        society_data: SocietyCreate
    ) -> Society:

        society = self.repository.get_by_id(society_id)

        if society is None:
            raise ValueError(
                f"Society {society_id} not found"
            )

        society.name = society_data.name
        society.address = society_data.address

        return self.repository.update(society)
       
    
    def get_society_by_id(
            self,
            id: SocietyCreate
        )-> Society:
            return self.repository.get_by_Id(id=id)
        
        
    def get_all_societies(self) -> list[Society]:
        return self.repository.get_all()
