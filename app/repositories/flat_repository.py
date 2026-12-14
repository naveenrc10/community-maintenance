from sqlalchemy.orm import Session

from app.models.flat_model import Flat


class FlatRepository:

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create(
        self,
        flat: Flat
    ) -> Flat:
        self.db.add(flat)
        self.db.commit()
        self.db.refresh(flat)

        return flat

    def get_by_id(
        self,
        flat_id: int
    ) -> Flat | None:
        return self.db.get(
            Flat,
            flat_id
        )

    def get_all(
        self
    ) -> list[Flat]:
        return (
            self.db.query(Flat)
            .all()
        )

    def get_by_building_id(
        self,
        building_id: int
    ) -> list[Flat]:
        return (
            self.db.query(Flat)
            .filter(
                Flat.building_id == building_id
            )
            .all()
        )

    def get_by_number(
        self,
        flat_number: str,
        building_id: int
    ) -> Flat | None:
        return (
            self.db.query(Flat)
            .filter(
                Flat.flat_number == flat_number,
                Flat.building_id == building_id
            )
            .first()
        )

    def update(
        self,
        flat: Flat
    ) -> Flat:
        self.db.commit()
        self.db.refresh(flat)

        return flat

    def delete(
        self,
        flat: Flat
    ) -> None:
        self.db.delete(flat)
        self.db.commit()