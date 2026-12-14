from sqlalchemy.orm import Session

from app.models.maintenance_bill import (
    MaintenanceBill
)


class MaintenanceBillRepository:

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create(
        self,
        bill: MaintenanceBill
    ) -> MaintenanceBill:

        self.db.add(bill)

        self.db.commit()

        self.db.refresh(bill)

        return bill

    def get_by_id(
        self,
        bill_id: int
    ) -> MaintenanceBill | None:

        return self.db.get(
            MaintenanceBill,
            bill_id
        )

    def get_by_bill_number(
        self,
        bill_number: str
    ) -> MaintenanceBill | None:

        return (
            self.db.query(MaintenanceBill)
            .filter(
                MaintenanceBill.bill_number
                == bill_number
            )
            .first()
        )

    def get_by_flat_id(
        self,
        flat_id: int
    ) -> list[MaintenanceBill]:

        return (
            self.db.query(MaintenanceBill)
            .filter(
                MaintenanceBill.flat_id == flat_id
            )
            .all()
        )

    def get_by_society_id(
        self,
        society_id: int
    ) -> list[MaintenanceBill]:

        return (
            self.db.query(MaintenanceBill)
            .filter(
                MaintenanceBill.society_id
                == society_id
            )
            .all()
        )

    def get_by_month(
        self,
        society_id: int,
        bill_month: int,
        bill_year: int
    ) -> list[MaintenanceBill]:

        return (
            self.db.query(MaintenanceBill)
            .filter(
                MaintenanceBill.society_id
                == society_id,

                MaintenanceBill.bill_month
                == bill_month,

                MaintenanceBill.bill_year
                == bill_year
            )
            .all()
        )

    def bill_exists(
        self,
        society_id: int,
        flat_id: int,
        bill_month: int,
        bill_year: int
    ) -> bool:

        bill = (
            self.db.query(MaintenanceBill)
            .filter(
                MaintenanceBill.society_id
                == society_id,

                MaintenanceBill.flat_id
                == flat_id,

                MaintenanceBill.bill_month
                == bill_month,

                MaintenanceBill.bill_year
                == bill_year
            )
            .first()
        )

        return bill is not None

    def get_all(
        self
    ) -> list[MaintenanceBill]:

        return (
            self.db.query(
                MaintenanceBill
            )
            .all()
        )

    def update(
        self,
        bill: MaintenanceBill
    ) -> MaintenanceBill:

        self.db.commit()

        self.db.refresh(bill)

        return bill

    def delete(
        self,
        bill: MaintenanceBill
    ) -> None:

        self.db.delete(bill)

        self.db.commit()