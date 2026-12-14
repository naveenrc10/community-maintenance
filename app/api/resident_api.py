from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.resident_schema import (ResidentCreate,ResidentResponse)
from app.schemas.vehicle_schema import VehicleResponse

from app.services.resident_service import ResidentService

from app.services.vehicle_service import VehicleService


router = APIRouter(
    prefix="/residents",
    tags=["Residents"]
)


@router.post(
    "",
    response_model=ResidentResponse
)
def create_resident(
    resident: ResidentCreate,
    db: Session = Depends(get_db)
):
    service = ResidentService(db)

    return service.create_resident(
        resident
    )


@router.get(
    "/{resident_id}",
    response_model=ResidentResponse
)
def get_resident(
    resident_id: int,
    db: Session = Depends(get_db)
):
    service = ResidentService(db)

    return service.get_resident(
        resident_id
    )


@router.get(
    "",
    response_model=list[ResidentResponse]
)
def get_all_residents(
    db: Session = Depends(get_db)
):
    service = ResidentService(db)

    return service.get_all_residents()


@router.put(
    "/{resident_id}",
    response_model=ResidentResponse
)
def update_resident(
    resident_id: int,
    resident: ResidentCreate,
    db: Session = Depends(get_db)
):
    service = ResidentService(db)

    return service.update_resident(
        resident_id,
        resident
    )


@router.delete(
    "/{resident_id}"
)
def delete_resident(
    resident_id: int,
    db: Session = Depends(get_db)
):
    service = ResidentService(db)

    service.delete_resident(
        resident_id
    )

    return {
        "message":
        "Resident deleted successfully"
    }
    
@router.get(
    "/{resident_id}/vehicles",
    response_model=list[VehicleResponse]
)
def get_flat_residents(
    resident_id: int,
    db: Session = Depends(get_db)
):
    service = VehicleService(db)

    return service.get_vehicles_by_resident(resident_id)