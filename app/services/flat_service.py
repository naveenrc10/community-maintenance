from sqlalchemy.orm import Session

from app.models.flat_model import Flat
from app.repositories.flat_repository import FlatRepository
from app.repositories.building_repository import BuildingRepository
from app.schemas.flat_schema import FlatCreate


class FlatService:

    def __init__(
        self,
        db: Session
    ):
        self.repository = FlatRepository(db)
        self.building_repository = (
            BuildingRepository(db)
        )

    def create_flat(
        self,
        flat_data: FlatCreate
    ) -> Flat:

        building = (
            self.building_repository.get_by_id(
                flat_data.building_id
            )
        )

        if building is None:
            raise ValueError(
                "Building not found"
            )

        existing_flat = (
            self.repository.get_by_number(
                flat_data.flat_number,
                flat_data.building_id
            )
        )

        if existing_flat:
            raise ValueError(
                "Flat already exists"
            )

        flat = Flat(
            flat_number=flat_data.flat_number,
            floor_number=flat_data.floor_number,
            building_id=flat_data.building_id
        )

        return self.repository.create(flat)

    def get_flat(
        self,
        flat_id: int
    ) -> Flat:

        flat = self.repository.get_by_id(
            flat_id
        )

        if flat is None:
            raise ValueError(
                f"Flat {flat_id} not found"
            )

        return flat

    def get_all_flats(
        self
    ) -> list[Flat]:
        return self.repository.get_all()

    def update_flat(
        self,
        flat_id: int,
        flat_data: FlatCreate
    ) -> Flat:

        flat = self.repository.get_by_id(
            flat_id
        )

        if flat is None:
            raise ValueError(
                f"Flat {flat_id} not found"
            )

        flat.flat_number = flat_data.flat_number
        flat.floor_number = flat_data.floor_number
        flat.building_id = flat_data.building_id

        return self.repository.update(
            flat
        )

    def delete_flat(
        self,
        flat_id: int
    ) -> None:

        flat = self.repository.get_by_id(
            flat_id
        )

        if flat is None:
            raise ValueError(
                f"Flat {flat_id} not found"
            )

        self.repository.delete(flat)