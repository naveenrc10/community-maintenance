from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.database.base import Base


class Vehicle(Base):
    __tablename__ = "vehicle"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    vehicle_number: Mapped[str] = mapped_column(
        String(20)
    )

    vehicle_type: Mapped[str] = mapped_column(
        String(20)
    )

    make: Mapped[str] = mapped_column(
        String(100)
    )

    model: Mapped[str] = mapped_column(
        String(100)
    )

    resident_id: Mapped[int] = mapped_column(
        ForeignKey("resident.id")
    )

    resident = relationship(
        "Resident",
        back_populates="vehicles"
    )