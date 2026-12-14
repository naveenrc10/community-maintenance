from sqlalchemy import ForeignKey
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.database.base import Base
from app.models.flat_model import Flat


class Building(Base):

    __tablename__ = "building"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100), nullable=False)

    Multiplication_Factor2: Mapped[float] = mapped_column(nullable=True)

    reference_id1: Mapped[str] = mapped_column(String(50), nullable=True)

    reference_id2: Mapped[str] = mapped_column(String(50), nullable=True)

    society_id: Mapped[int] = mapped_column(ForeignKey("society.id"), nullable=False)

    society = relationship("Society", back_populates="buildings")

    flats: Mapped[list["Flat"]] = relationship("Flat", back_populates="building")
