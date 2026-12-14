from pydantic import BaseModel


class ResidentCreate(BaseModel):
    first_name: str
    last_name: str
    mobile_number: str
    email: str
    flat_id: int


class ResidentResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    mobile_number: str
    email: str
    flat_id: int

    class Config:
        from_attributes = True