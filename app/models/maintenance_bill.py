from datetime import date

from sqlalchemy import Date
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.database.base import Base


class MaintenanceBill(Base):
    __tablename__ = "maintenance_bill"

    id: Mapped[int] = mapped_column(primary_key=True)

    bill_number: Mapped[str] = mapped_column(String(50), unique=True)

    society_id: Mapped[int] = mapped_column(ForeignKey("society.id"))

    building_id: Mapped[int] = mapped_column(ForeignKey("building.id"))

    flat_id: Mapped[int] = mapped_column(ForeignKey("flat.id"))

    configuration_id: Mapped[int] = mapped_column(
        ForeignKey("maintenance_configuration.id")
    )

    bill_month: Mapped[int] = mapped_column(Integer)

    bill_year: Mapped[int] = mapped_column(Integer)

    bill_date: Mapped[date] = mapped_column(Date)

    due_date: Mapped[date] = mapped_column(Date)

    area: Mapped[float] = mapped_column(Float)

    rate_per_sqft: Mapped[float] = mapped_column(Float)

    bill_amount: Mapped[float] = mapped_column(Float)

    status: Mapped[str] = mapped_column(String(20))

    society = relationship("Society")

    flat = relationship("Flat")

    building = relationship("Building")

    configuration = relationship("MaintenanceConfiguration")
