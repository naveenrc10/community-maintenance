from sqlalchemy.orm import Session

from app.models.resident_model import Resident


class ResidentRepository:

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create(
        self,
        resident: Resident
    ) -> Resident:
        self.db.add(resident)
        self.db.commit()
        self.db.refresh(resident)

        return resident

    def get_by_id(
        self,
        resident_id: int
    ) -> Resident | None:
        return self.db.get(
            Resident,
            resident_id
        )

    def get_all(
        self
    ) -> list[Resident]:
        return self.db.query(
            Resident
        ).all()

    def get_by_flat_id(
        self,
        flat_id: int
    ) -> list[Resident]:
        return (
            self.db.query(Resident)
            .filter(
                Resident.flat_id == flat_id
            )
            .all()
        )

    def get_by_email(
        self,
        email: str
    ) -> Resident | None:
        return (
            self.db.query(Resident)
            .filter(
                Resident.email == email
            )
            .first()
        )

    def update(
        self,
        resident: Resident
    ) -> Resident:
        self.db.commit()
        self.db.refresh(resident)

        return resident

    def delete(
        self,
        resident: Resident
    ) -> None:
        self.db.delete(resident)
        self.db.commit()