from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base

"""
Movie ↔ Production Country
"""
class MovieProductionCountry(Base):
    __tablename__="movieProductionCountries"

    movieId: Mapped[int]=mapped_column(
        ForeignKey("movies.movieId"),
        primary_key=True
    )
    countryCode: Mapped[str]=mapped_column(
        ForeignKey("productionCountries.countryCode"),
        primary_key=True
    )