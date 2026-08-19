from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base

"""
PURPOSE:
Stores,

Movie
 ↓
Actor
 ↓
Character
 ↓
Billing Order

Ex:
603 | 6384 | Neo      | 0
603 | 2975 | Morpheus | 1
"""
class MovieCast(Base):
    __tablename__="movieCast"

    movieId: Mapped[int]=mapped_column(
        ForeignKey("movies.movieId"),
        primary_key=True
    )
    personId: Mapped[int]=mapped_column(
        ForeignKey("people.personId"),
        primary_key=True
    )
    character: Mapped[str|None]=mapped_column(
        String(255),
        nullable=True
    )
    castOrder: Mapped[int|None]=mapped_column(
        Integer,
        nullable=True
    )