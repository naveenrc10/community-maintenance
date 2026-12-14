from datetime import date

from pydantic import BaseModel


class MaintenanceConfigurationCreate(
    BaseModel
):
    society_id: int

    maintenance_type: str

    rate_per_sqft: float | None = None

    fixed_amount: float | None = None

    effective_from: date

    active: bool = True


class MaintenanceConfigurationResponse(
    BaseModel
):
    id: int

    society_id: int

    maintenance_type: str

    rate_per_sqft: float | None

    fixed_amount: float | None

    effective_from: date

    active: bool

    class Config:
        from_attributes = True