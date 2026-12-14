from datetime import date

from sqlalchemy import Boolean
from sqlalchemy import Date
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.database.base import Base


class MaintenanceConfiguration(Base):
    __tablename__ = "maintenance_configuration"

    id: Mapped[int] = mapped_column(primary_key=True)

    society_id: Mapped[int] = mapped_column(ForeignKey("society.id"))

    maintenance_type: Mapped[str] = mapped_column(String(20))

    Multiplication_Factor1: Mapped[float | None] = mapped_column(Float, nullable=True)

    fixed_amount: Mapped[float | None] = mapped_column(Float, nullable=True)

    effective_from: Mapped[date] = mapped_column(Date)

    active: Mapped[bool] = mapped_column(Boolean, default=True)

    society = relationship("Society")
