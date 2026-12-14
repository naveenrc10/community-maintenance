from datetime import date

from sqlalchemy.orm import Session

from app.models.maintenance_bill import MaintenanceBill
from app.repositories.society_repository import SocietyRepository
from app.repositories.building_repository import BuildingRepository
from app.repositories.flat_repository import FlatRepository
from app.repositories.maintenance_configuration_repository import (
    MaintenanceConfigurationRepository,
)
from app.repositories.MaintenanceBillRepository import MaintenanceBillRepository
from app.schemas.maintenance_bill import GenerateBillRequest


class MaintenanceBillService:

    def __init__(self, db: Session):
        self.bill_repository = MaintenanceBillRepository(db)
        self.society_repository = SocietyRepository(db)
        self.building_repository = BuildingRepository(db)
        self.flat_repository = FlatRepository(db)
        self.configuration_repository = MaintenanceConfigurationRepository(db)

    def generate_bill_number(
        self,
        year: int,
        month: int,
        flat_id: int,
        building_id: int,
        society_id: int,
    ) -> str:

        if flat_id == 0:
            return f"MB-{society_id}-{building_id}-{year}-{month:02d}"
        else:
            return f"MB-{society_id}-{flat_id}-{year}-{month:02d}"

    def calculate_amount(
        self, Multiplication_Factor1: float, Multiplication_Factor2: float
    ) -> float:
        return Multiplication_Factor1 * Multiplication_Factor2

    def generate_monthly_bills(
        self,
        request: GenerateBillRequest,
    ) -> list[MaintenanceBill]:

        generated_bills: list[MaintenanceBill] = []
        society_id = request.society_id
        society = self.society_repository.get_by_id(society_id)
        if society is None:
            raise ValueError("Society not found")

        configuration = self.configuration_repository.get_active_by_society(society_id)

        if configuration is None:
            raise ValueError("configuration not found")

        buildings = self.building_repository.get_by_society_id(society_id)

        for building in buildings:
            Multiplication_Factor2 = building.Multiplication_Factor2
            if Multiplication_Factor2 > 0.0:
                amount = (
                    self.calculate_amount(
                        configuration.Multiplication_Factor1, Multiplication_Factor2
                    )
                    + configuration.fixed_amount
                )
                bill_number = self.generate_bill_number(
                    request.bill_year, request.bill_month, building.id, 0, society_id
                )

                bill = MaintenanceBill(
                    bill_number=bill_number,
                    amount=amount,
                    society_id=society_id,
                    building_id=building.id,
                    bill_month=request.bill_month,
                    bill_year=request.bill_year,
                    bill_date=date.today(),
                    status="PENDING",
                    due_date=request.due_date,
                )

                saved_bill = self.bill_repository.create(bill)
                generated_bills.append(saved_bill)

                return generated_bills
