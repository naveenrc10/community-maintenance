from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from app.database.base import Base
from app.models.building_model import Building



class Society(Base):

    __tablename__ = "society"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100),nullable=False)

    address: Mapped[str] = mapped_column(String(200), nullable=False)

    buildings:Mapped[list["Building"]] = relationship(
        "Building",
        back_populates="society"
    )