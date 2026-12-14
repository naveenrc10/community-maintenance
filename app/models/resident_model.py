from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.database.base import Base


class Resident(Base):
    __tablename__ = "resident"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    first_name: Mapped[str] = mapped_column(
        String(100)
    )

    last_name: Mapped[str] = mapped_column(
        String(100)
    )

    mobile_number: Mapped[str] = mapped_column(
        String(20)
    )

    email: Mapped[str] = mapped_column(
        String(255)
    )

    flat_id: Mapped[int] = mapped_column(
        ForeignKey("flat.id")
    )

    flat = relationship(
        "Flat",
        back_populates="resident"
    )
    
    vehicles = relationship(
        "Vehicle",
        back_populates="resident"
    )