from pydantic import BaseModel


class FlatCreate(BaseModel):
    flat_number: str
    floor_number: int
    building_id: int


class FlatResponse(BaseModel):
    id: int
    flat_number: str
    floor_number: int
    building_id: int

    class Config:
        from_attributes = True