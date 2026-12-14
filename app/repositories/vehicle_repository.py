from sqlalchemy.orm import Session

from app.models.vehicle_model import Vehicle


class VehicleRepository:

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create(
        self,
        vehicle: Vehicle
    ) -> Vehicle:
        self.db.add(vehicle)
        self.db.commit()
        self.db.refresh(vehicle)

        return vehicle

    def get_by_id(
        self,
        vehicle_id: int
    ) -> Vehicle | None:
        return self.db.get(
            Vehicle,
            vehicle_id
        )

    def get_all(
        self
    ) -> list[Vehicle]:
        return (
            self.db.query(Vehicle)
            .all()
        )

    def get_by_resident_id(
        self,
        resident_id: int
    ) -> list[Vehicle]:
        return (
            self.db.query(Vehicle)
            .filter(
                Vehicle.resident_id == resident_id
            )
            .all()
        )

    def get_by_vehicle_number(
        self,
        vehicle_number: str
    ) -> Vehicle | None:
        return (
            self.db.query(Vehicle)
            .filter(
                Vehicle.vehicle_number == vehicle_number
            )
            .first()
        )

    def update(
        self,
        vehicle: Vehicle
    ) -> Vehicle:
        self.db.commit()
        self.db.refresh(vehicle)

        return vehicle

    def delete(
        self,
        vehicle: Vehicle
    ) -> None:
        self.db.delete(vehicle)
        self.db.commit()
