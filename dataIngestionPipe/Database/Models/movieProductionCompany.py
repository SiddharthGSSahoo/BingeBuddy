from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base


"""
Movie ↔ Production Company
"""
class MovieProductionCompany(Base):
    __tablename__="movieProductionCompanies"

    movieId: Mapped[int]=mapped_column(
        ForeignKey("movies.movieId"),
        primary_key=True
    )
    companyId: Mapped[int]=mapped_column(
        ForeignKey("productionCompanies.companyId"),
        primary_key=True
    )