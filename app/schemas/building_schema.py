from pydantic import BaseModel,Field


class BuildingCreate(BaseModel):
    name: str = Field(min_length=1,max_length=100)
    society_id: int


class BuildingResponse(BaseModel):
    id: int
    name: str
    society_id: int

    class Config:
        from_attributes = True