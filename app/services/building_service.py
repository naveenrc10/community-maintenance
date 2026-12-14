from app.repositories.building_repository import BuildingRepository
from app.schemas.building_schema import BuildingCreate,BuildingResponse,BuildingUpate
from sqlalchemy.orm import Session
from app.models.building_model import Building

class BuildingService:
    def __init__(self,db: Session):
        self.db = db
        self.repository  = BuildingRepository(self.db)

    def create_building(
        self,
        request: BuildingCreate
    ) -> Building:
       
        return self.repository.create(
            name=request.name  ,          
            society_id=request.society_id
        )
        
    def update_building(
            self,
            id: int,
            building_data: BuildingUpate
        ) -> Building:
    
            building = self.repository.get_by_id(id)
    
            if building is None:
                raise ValueError(
                    f"Building {id} not found"
                )
    
            building.name = building_data.name
            
               
            return self.repository.update(building)
           
    
    
    def get_building_by_id(
            self,
            id: BuildingCreate
        )-> Building:
            return self.repository.get_by_Id(id=id)
        
        
    def get_all_buildings(
    self
    ):
        return self.repository.get_all()
