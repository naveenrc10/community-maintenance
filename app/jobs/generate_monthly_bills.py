from datetime import date
from app.database.session import SessionLocal
from app.services.maintenance_bill_service import MaintenanceBillService
from app.schemas.maintenance_bill import GenerateBillRequest
from app.repositories.society_repository import SocietyRepository


def generate_monthly_bills_job():

    db = SessionLocal()

    try:

        service = MaintenanceBillService(db)
        society_repository = SocietyRepository(db)
        society_list = society_repository.get_all()

        for society in society_list:
            print(
                f"started Bill generation for society {society.name} - {date.today().year} - {date.today().month}"
            )
            request = GenerateBillRequest(
                society_id=society.id,
                bill_month=date.today().month,
                bill_year=date.today().year,
                due_date=date.today().replace(day=10),
            )
            service.generate_monthly_bills(request)
        print("Bills generated")

    finally:
        db.close()
