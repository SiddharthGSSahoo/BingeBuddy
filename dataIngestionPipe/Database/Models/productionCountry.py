from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base

"""
IN → India
GB → United Kingdom
US → United States of America
"""
class ProductionCountry(Base):
    __tablename__="productionCountries"

    countryCode: Mapped[str]=mapped_column(
        String(10),
        primary_key=True
    )
    name: Mapped[str]=mapped_column(
        String(100),
        nullable=False
    )