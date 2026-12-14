from sqlalchemy.orm import Session

from app.models.resident_model import Resident

from app.repositories.flat_repository import FlatRepository
from app.repositories.resident_repository import ResidentRepository

from app.schemas.resident_schema import ResidentCreate


class ResidentService:

    def __init__(
        self,
        db: Session
    ):
        self.repository = ResidentRepository(db)
        self.flat_repository = FlatRepository(db)

    def create_resident(
        self,
        resident_data: ResidentCreate
    ) -> Resident:

        flat = (
            self.flat_repository.get_by_id(
                resident_data.flat_id
            )
        )

        if flat is None:
            raise ValueError(
                "Flat not found"
            )

        resident = (
            self.repository.get_by_email(
                resident_data.email
            )
        )

        if resident:
            raise ValueError(
                "Resident email already exists"
            )

        new_resident = Resident(
            first_name=resident_data.first_name,
            last_name=resident_data.last_name,
            mobile_number=resident_data.mobile_number,
            email=resident_data.email,
            flat_id=resident_data.flat_id
        )

        return self.repository.create(
            new_resident
        )

    def get_resident(
        self,
        resident_id: int
    ) -> Resident:

        resident = (
            self.repository.get_by_id(
                resident_id
            )
        )

        if resident is None:
            raise ValueError(
                f"Resident {resident_id} not found"
            )

        return resident

    def get_all_residents(
        self
    ) -> list[Resident]:
        return self.repository.get_all()

    def get_residents_by_flatid(
        self,
        flat_id:int
    ) -> list[Resident]:
        flat = self.flat_repository.get_by_id(flat_id)
        if flat is None:
            raise ValueError(
            "Flat not found"
        )
        return self.repository.get_by_flat_id(flat_id)
            
    

    def update_resident(
        self,
        resident_id: int,
        resident_data: ResidentCreate
    ) -> Resident:

        resident = (
            self.repository.get_by_id(
                resident_id
            )
        )

        if resident is None:
            raise ValueError(
                f"Resident {resident_id} not found"
            )

        resident.first_name = (
            resident_data.first_name
        )

        resident.last_name = (
            resident_data.last_name
        )

        resident.mobile_number = (
            resident_data.mobile_number
        )

        resident.email = (
            resident_data.email
        )

        resident.flat_id = (
            resident_data.flat_id
        )

        return self.repository.update(
            resident
        )

    def delete_resident(
        self,
        resident_id: int
    ) -> None:

        resident = (
            self.repository.get_by_id(
                resident_id
            )
        )

        if resident is None:
            ValueError(
                f"Resident {resident_id} not found"
            )

        self.repository.delete(
            resident
        )