from datetime import date

from pydantic import BaseModel

from pydantic import Field

class MaintenanceBillCreate(BaseModel):

    society_id: int

    flat_id: int

    configuration_id: int
    
    building_id: int

    bill_month: int

    bill_year: int

    bill_date: date

    due_date: date

    area: float

    rate_per_sqft: float

    bill_amount: float

    status: str


class MaintenanceBillResponse(BaseModel):

    id: int

    bill_number: str

    society_id: int

    flat_id: int
    
    building_id: int

    configuration_id: int

    bill_month: int

    bill_year: int

    bill_date: date

    due_date: date

    area: float

    rate_per_sqft: float

    bill_amount: float

    status: str

    class Config:
        from_attributes = True
        
class GenerateBillRequest(BaseModel):

    society_id: int = Field(
        gt=0
    )
      

    bill_month: int = Field(
        ge=1,
        le=12
    )

    bill_year: int = Field(
        ge=2024
    )

    due_date: date