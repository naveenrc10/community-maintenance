from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy import Integer

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.database.base import Base


class Flat(Base):
    __tablename__ = "flat"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    flat_number: Mapped[str] = mapped_column(
        String(20)
    )

    floor_number: Mapped[int] = mapped_column(
        Integer
    )

    building_id: Mapped[int] = mapped_column(
        ForeignKey("building.id")
    )

    building = relationship(
        "Building",
        back_populates="flats"
    )
    
    residents = relationship(
        "Resident",
        back_populates="flat",
        cascade="all, delete-orphan"
    )
    
    
    
    
    