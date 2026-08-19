from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base

"""
PURPOSE:
Stores crew roles.

Ex:
603 | 1091 | Production | Producer
603 | 4949 | Sound      | Original Music Composer
"""
class MovieCrew(Base):
    __tablename__="movieCrew"

    movieId: Mapped[int]=mapped_column(
        ForeignKey("movies.movieId"),
        primary_key=True
    )
    personId: Mapped[int]=mapped_column(
        ForeignKey("people.personId"),
        primary_key=True
    )
    department: Mapped[str|None]=mapped_column(
        String(100),
        nullable=True
    )
    job: Mapped[str|None]=mapped_column(
        String(255),
        nullable=True
    )