from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.vehicle_schema import (
    VehicleCreate,
    VehicleResponse
)

from app.services.vehicle_service import (
    VehicleService
)

router = APIRouter(
    prefix="/vehicles",
    tags=["Vehicles"]
)


@router.post(
    "",
    response_model=VehicleResponse
)
def create_vehicle(
    vehicle: VehicleCreate,
    db: Session = Depends(get_db)
):
    service = VehicleService(db)

    return service.create_vehicle(
        vehicle
    )


@router.get(
    "/{vehicle_id}",
    response_model=VehicleResponse
)
def get_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db)
):
    service = VehicleService(db)

    return service.get_vehicle(
        vehicle_id
    )


@router.get(
    "",
    response_model=list[VehicleResponse]
)
def get_all_vehicles(
    db: Session = Depends(get_db)
):
    service = VehicleService(db)

    return service.get_all_vehicles()




@router.put(
    "/{vehicle_id}",
    response_model=VehicleResponse
)
def update_vehicle(
    vehicle_id: int,
    vehicle: VehicleCreate,
    db: Session = Depends(get_db)
):
    service = VehicleService(db)

    return service.update_vehicle(
        vehicle_id,
        vehicle
    )


@router.delete(
    "/{vehicle_id}"
)
def delete_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db)
):
    service = VehicleService(db)

    service.delete_vehicle(vehicle_id)

    return {
        "message":
        "Vehicle deleted successfully"
    }