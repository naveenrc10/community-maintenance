from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.society_schema import SocietyCreate,SocietyResponse

from app.services.society_service import SocietyService

router = APIRouter(
    prefix="/society",
    tags=["society"]
)


@router.post(
    "",
    response_model=SocietyResponse
)
def create_society(
    society: SocietyCreate,
    db: Session = Depends(get_db)
):
    service = SocietyService(db=db)

    return service.create_society(society)


@router.get(
    "/{society_id}",
    response_model=SocietyResponse
)
def get_society(
    society_id: int,
    db: Session = Depends(get_db)
):
    service = SocietyService(db)

    return service.get_society_by_id(society_id)


@router.get(
    "/",
    response_model=list[SocietyResponse]
)
def get_all_societies(
    db: Session = Depends(get_db)
):
    service = SocietyService(db)

    return service.get_all_societies()


@router.put(
    "/{society_id}",
    response_model=SocietyResponse
)
def update_society(
    society_id: int,
    society: SocietyCreate,
    db: Session = Depends(get_db)
):
    service = SocietyService(db)

    return service.update_society(society_id=society_id,society_data= society)
