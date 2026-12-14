from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.maintenance_configuration import (
    MaintenanceConfigurationCreate,
    MaintenanceConfigurationResponse
)

from app.services.maintenance_configuration_service import (
    MaintenanceConfigurationService
)


router = APIRouter(
    prefix="/maintenance-configurations",
    tags=["Maintenance Configuration"]
)


@router.post(
    "",
    response_model=
    MaintenanceConfigurationResponse
)
def create_configuration(
    configuration:
    MaintenanceConfigurationCreate,

    db: Session =
    Depends(get_db)
):

    service = (
        MaintenanceConfigurationService(db)
    )

    return service.create_configuration(
        configuration
    )


@router.get(
    "/{configuration_id}",
    response_model=
    MaintenanceConfigurationResponse
)
def get_configuration(
    configuration_id: int,
    db: Session = Depends(get_db)
):

    service = (
        MaintenanceConfigurationService(db)
    )

    return service.get_configuration(
        configuration_id
    )