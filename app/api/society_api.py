from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_session
from app.services.society_service import SocietyService

router = APIRouter(
    prefix="/societies",
    tags=["Societies"]
)


@router.get("/")
def get_societies(
    db: Session = get_session()
):
    service = SocietyService()

    return service.get_all_societies(
        session=db
    )