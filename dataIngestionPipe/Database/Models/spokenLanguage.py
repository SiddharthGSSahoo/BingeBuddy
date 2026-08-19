from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base


"""
en → English
hi → Hindi
ja → Japanese
"""
class SpokenLanguage(Base):
    __tablename__="spokenLanguages"

    languageCode: Mapped[str]=mapped_column(
        String(10),
        primary_key=True
    )
    name: Mapped[str]=mapped_column(
        String(100),
        nullable=False
    )
    englishName: Mapped[str|None]=mapped_column(
        String(100),
        nullable=True
    )