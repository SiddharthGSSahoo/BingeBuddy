from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base

"""
PURPOSE:
Connects movies ↔ genres.

The Combination:
movieId + genreId is the Primary Key, 
So the Same Genre cannot accidentally be attached to the same Movie Twice.

Ex:
603 → 28
603 → 878
"""
class MovieGenre(Base):
    __tablename__="movieGenres"

    movieId: Mapped[int]=mapped_column(
        ForeignKey("movies.movieId"),
        primary_key=True
    )
    genreId: Mapped[int]=mapped_column(
        ForeignKey("genres.genreId"),
        primary_key=True
    )