from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.services.society_service import SocietyService
from app.database.dependencies import get_db
from fastapi import Depends

router    = APIRouter(
    prefix="/societies",
    tags=["Societies"]
)


@router.get("/")
def get_societies(
    db: Session = Depends(get_db)
):
    service = SocietyService()

    return service.get_all_societies(
        session=db
    )
    
