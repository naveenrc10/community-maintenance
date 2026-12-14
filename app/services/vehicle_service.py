from sqlalchemy.orm import Session

from app.models.vehicle_model import Vehicle

from app.repositories.vehicle_repository import (
    VehicleRepository
)

from app.repositories.resident_repository import (
    ResidentRepository
)

from app.schemas.vehicle_schema import VehicleCreate


class VehicleService:

    def __init__(
        self,
        db: Session
    ):
        self.repository = VehicleRepository(db)

        self.resident_repository = (
            ResidentRepository(db)
        )

    def create_vehicle(
        self,
        vehicle_data: VehicleCreate
    ) -> Vehicle:

        resident = (
            self.resident_repository.get_by_id(
                vehicle_data.resident_id
            )
        )

        if resident is None:
            raise ValueError(
                "Resident not found"
            )

        existing_vehicle = (
            self.repository.get_by_vehicle_number(
                vehicle_data.vehicle_number
            )
        )

        if existing_vehicle:
            raise ValueError(
                "Vehicle already exists"
            )

        vehicle = Vehicle(
            vehicle_number=vehicle_data.vehicle_number,
            vehicle_type=vehicle_data.vehicle_type,
            make=vehicle_data.make,
            model=vehicle_data.model,
            resident_id=vehicle_data.resident_id
        )

        return self.repository.create(
            vehicle
        )

    def get_vehicle(
        self,
        vehicle_id: int
    ) -> Vehicle:

        vehicle = (
            self.repository.get_by_id(vehicle_id)
        )

        if vehicle is None:
            raise ValueError(
                f"Vehicle {vehicle_id} not found"
            )

        return vehicle

    def get_all_vehicles(
        self
    ) -> list[Vehicle]:
        return self.repository.get_all()

    def get_vehicles_by_resident(
        self,
        resident_id: int
    ) -> list[Vehicle]:
        return (
            self.repository.get_by_resident_id(
                resident_id
            )
        )

    def update_vehicle(
        self,
        vehicle_id: int,
        vehicle_data: VehicleCreate
    ) -> Vehicle:

        vehicle = (
            self.repository.get_by_id(vehicle_id)
        )

        if vehicle is None:
            raise ValueError(
                f"Vehicle {vehicle_id} not found"
            )

        vehicle.vehicle_number = (
            vehicle_data.vehicle_number
        )

        vehicle.vehicle_type = (
            vehicle_data.vehicle_type
        )

        vehicle.make = vehicle_data.make

        vehicle.model = vehicle_data.model

        vehicle.resident_id = (
            vehicle_data.resident_id
        )

        return self.repository.update(
            vehicle
        )

    def delete_vehicle(
        self,
        vehicle_id: int
    ) -> None:

        vehicle = (
            self.repository.get_by_id(vehicle_id)
        )

        if vehicle is None:
            raise ValueError(
                f"Vehicle {vehicle_id} not found"
            )

        self.repository.delete(vehicle)