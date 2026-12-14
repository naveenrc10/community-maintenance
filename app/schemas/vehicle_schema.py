from pydantic import BaseModel


class VehicleCreate(BaseModel):
    vehicle_number: str
    vehicle_type: str
    make: str
    model: str
    resident_id: int


class VehicleResponse(BaseModel):
    id: int
    vehicle_number: str
    vehicle_type: str
    make: str
    model: str
    resident_id: int

    class Config:
        from_attributes = True