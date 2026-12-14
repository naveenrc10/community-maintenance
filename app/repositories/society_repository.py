from app.models.society_model import Society
from sqlalchemy.orm import Session
class SocietyRepository:
    
    
    def __init__(self, db: Session):
        self.db = db
        
        
    def create(
        self,
        name:str,
        address:str
    ):
        society = Society(
            name=name,
            address=address
        )
        self.db.add(society)
        self.db.commit()
        self.db.refresh(society)
        return society
    
    
    def get_by_id(
            self,
            id:int
            
        ) -> Society | None :
            
            return self.db.get(
                Society,
                id
            )
        
    def get_by_name(
        self,
        name: str
    ) -> Society | None:
        return (
            self.db.query(Society)
            .filter(Society.name == name)
            .first()
        )
        
    def get_all(self) -> list[Society]:
        return self.db.query(Society).all()
    
    def update(
        self,
        society: Society
    ) -> Society:
        self.db.commit()
        self.db.refresh(society)

        return society