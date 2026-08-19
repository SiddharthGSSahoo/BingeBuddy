from datetime import datetime, timezone
from sqlalchemy import BigInteger, Date, DateTime, Integer, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column
from Database.Models.base import Base


class Movie(Base):
    __tablename__="movies"

    movieId: Mapped[int]=mapped_column(
        BigInteger,
        primary_key=True
    )
    title: Mapped[str]=mapped_column(
        Text,
        nullable=False
    )
    originalTitle: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )
    englishTitle: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )
    overview: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )
    releaseDate: Mapped[datetime|None]=mapped_column(
        Date,
        nullable=True
    )
    runtime: Mapped[int|None]=mapped_column(
        Integer,
        nullable=True
    )
    originalLanguage: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )
    posterPath: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )
    backdropPath: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )
    tmdbRating: Mapped[float|None]=mapped_column(
        Numeric(3,1),
        nullable=True
    )
    tmdbVoteCount: Mapped[int|None]=mapped_column(
        Integer,
        nullable=True
    )
    popularity: Mapped[float|None]=mapped_column(
        Numeric(12,3),
        nullable=True
    )
    budget: Mapped[int|None]=mapped_column(
        BigInteger,
        nullable=True
    )
    revenue: Mapped[int|None]=mapped_column(
        BigInteger,
        nullable=True
    )
    imdbId: Mapped[str|None]=mapped_column(
        Text,
        nullable=True,
        unique=True
    )
    createdAt: Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    updatedAt: Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    detailsFetchedAt: Mapped[datetime|None]=mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    lastRefreshedAt: Mapped[datetime|None]=mapped_column(
        DateTime(timezone=True),
        nullable=True
    )