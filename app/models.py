from datetime import datetime

from sqlalchemy import ForeignKey, UniqueConstraint, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Movie(Base):
    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    genre: Mapped[str]
    minutes: Mapped[int]


class Hall(Base):
    __tablename__ = "halls"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    rows: Mapped[int]
    seats_per_row: Mapped[int]


class Screening(Base):
    __tablename__ = "screenings"
    __table_args__ = (
        UniqueConstraint("hall_id", "starts_at", name="uq_screenings_hall_starts"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.id"))
    hall_id: Mapped[int] = mapped_column(ForeignKey("halls.id"))
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    price: Mapped[int]

    movie: Mapped[Movie] = relationship()
    hall: Mapped[Hall] = relationship()
