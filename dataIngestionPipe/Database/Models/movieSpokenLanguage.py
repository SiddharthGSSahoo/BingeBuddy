from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base


"""
Movie ↔ Spoken Language
"""
class MovieSpokenLanguage(Base):
    __tablename__="movieSpokenLanguages"

    movieId: Mapped[int]=mapped_column(
        ForeignKey("movies.movieId"),
        primary_key=True
    )
    languageCode: Mapped[str]=mapped_column(
        ForeignKey("spokenLanguages.languageCode"),
        primary_key=True
    )