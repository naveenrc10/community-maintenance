from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.flat_schema import FlatCreate,FlatResponse
from app.services.flat_service import FlatService
from app.services.resident_service import ResidentService
from app.schemas.resident_schema import ResidentResponse

router = APIRouter(
    prefix="/flats",
    tags=["Flats"]
)


@router.post(
    "",
    response_model=FlatResponse
)
def create_flat(
    flat: FlatCreate,
    db: Session = Depends(get_db)
):
    service = FlatService(db)

    return service.create_flat(flat)


@router.get(
    "/{flat_id}",
    response_model=FlatResponse
)
def get_flat(
    flat_id: int,
    db: Session = Depends(get_db)
):
    service = FlatService(db)

    return service.get_flat(flat_id)


@router.get(
    "",
    response_model=list[FlatResponse]
)
def get_all_flats(
    db: Session = Depends(get_db)
):
    service = FlatService(db)

    return service.get_all_flats()


@router.put(
    "/{flat_id}",
    response_model=FlatResponse
)
def update_flat(
    flat_id: int,
    flat: FlatCreate,
    db: Session = Depends(get_db)
):
    service = FlatService(db)

    return service.update_flat(
        flat_id,
        flat
    )


@router.delete(
    "/{flat_id}"
)
def delete_flat(
    flat_id: int,
    db: Session = Depends(get_db)
):
    service = FlatService(db)

    service.delete_flat(flat_id)

    return {
        "message":
        "Flat deleted successfully"
    }
    
    
@router.get(
    "/{flat_id}/residents",
    response_model=list[ResidentResponse]
)
def get_flat_residents(
    flat_id: int,
    db: Session = Depends(get_db)
):
    service = ResidentService(db)

    return service.get_residents_by_flat_id(
        flat_id
    )
