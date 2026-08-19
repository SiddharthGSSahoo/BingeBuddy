from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base

"""
Stores:
79  → Village Roadshow Pictures
174 → Warner Bros. Pictures
"""
class ProductionCompany(Base):
    __tablename__="productionCompanies"

    companyId: Mapped[int]=mapped_column(
        primary_key=True
    )
    name: Mapped[str]=mapped_column(
        String(255),
        nullable=False
    )
    logoPath: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )
    originCountry: Mapped[str|None]=mapped_column(
        String(10),
        nullable=True
    )