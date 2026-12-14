from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.building_schema import BuildingResponse,BuildingCreate,BuildingUpate
from app.services.building_service import BuildingService

router = APIRouter(
    prefix="/building",
    tags=["building"]
)


@router.post(
    "",
    response_model=BuildingCreate
)
def create_building(
    building: BuildingCreate,
    db: Session = Depends(get_db)
):
    service = BuildingService(db=db)

    return service.create_building(building)


@router.get(
    "/{building_id}",
    response_model=BuildingResponse
)
def get_society(
    building_id: int,
    db: Session = Depends(get_db)
):
    service = BuildingService(db)

    return service.get_building_by_id(building_id)


@router.put(
    "/{building_id}",
    response_model=BuildingResponse
)
def update_building(
    building_id: int,
    bulding_data: BuildingUpate,
    db: Session = Depends(get_db),

):
    service = BuildingService(db)
    return service.update_building(building_id,bulding_data)


@router.get(
    "/",
    response_model=list[BuildingResponse]
)
def get_all_societies(
    db: Session = Depends(get_db)
):
    service = BuildingService(db)

    return service.get_all_buildings()