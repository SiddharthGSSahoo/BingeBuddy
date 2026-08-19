from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base

"""
PURPOSE:
Stores each TMDB Genre only Once.

Ex:
28  → Action
878 → Science Fiction
"""
class Genre(Base):
    __tablename__="genres"

    genreId: Mapped[int]=mapped_column(
        primary_key=True
    )
    name: Mapped[str]=mapped_column(
        String(100),
        nullable=False
    )