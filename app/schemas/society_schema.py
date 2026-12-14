from pydantic import BaseModel,Field


class SocietyCreate(BaseModel):
    
    name: str = Field(
        min_length=3,
        max_length=100
    )

    address: str = Field(
        min_length=5,
        max_length=200
    )
    
    
class SocietyUpdate(BaseModel):
        id: int
        name: str = Field(
            min_length=3,
            max_length=100
        )

        address: str = Field(
            min_length=5,
            max_length=200
        )
    
class SocietyResponse(BaseModel):
    id: int
    name: str
    address: str

    class Config:
        from_attributes = True