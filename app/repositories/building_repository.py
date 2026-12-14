from app.models.building_model import Building
from sqlalchemy.orm import Session

class BuildingRepository:
    
    def __init__(self, db: Session):
        self.db = db
            
            
    def create(
        self,
        name:str,
        society_id: int
    ):
        building = Building(
            name=name,
            society_id=society_id
        )
        self.db.add(building)
        self.db.commit()
        self.db.refresh(building)
        return building
    
    def update(
        self,
        id:int,
        name:str,
        society_id: int
    ):
        building = Building(
                    id= id,
                    name=name,
                    society_id=society_id
                )
        self.db.add(building)
        self.db.commit()
        
        
    def get_all(
        self,
        session
        ):
        return session.query(Building).all()
    
    
    def get_by_society_id(
        self,
        society_id: int
    ) -> list[Building]:
        return (
            self.db.query(Building)
            .filter(
                Building.society_id == society_id
            )
            .all()
        )


    def get_by_name(
        self,
        name: str,
      
    ) -> Building | None:
        return (
            self.db.query(Building)
            .filter(
                Building.name == name
            )
            .first()
        )
        
    def update(
        self,
        building: Building
    ) -> Building:
        self.db.commit()
        self.db.refresh(building)

        return building