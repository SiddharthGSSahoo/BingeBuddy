from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base

"""
PURPOSE:
One table for Actors, Directors, Writers, Producers, etc.
We store a Person Once, regardless of how many Movies they are involved in.

Ex:
6384 → Keanu Reeves
1091 → Joel Silver
"""
class Person(Base):
    __tablename__="people"

    personId: Mapped[int]=mapped_column(
        primary_key=True
    )
    name: Mapped[str]=mapped_column(
        String(255),
        nullable=False
    )
    profilePath: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )