from datetime import datetime
from uuid import uuid4

from sqlalchemy import ForeignKey, UniqueConstraint, DateTime, func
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


class Purchase(Base):
    __tablename__ = "purchases"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str]
    total: Mapped[int]
    status: Mapped[str] = mapped_column(default='paid')
    created: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    tickets: Mapped[list["Ticket"]] = relationship()


class Ticket(Base):
    __tablename__ = "tickets"
    __table_args__ = ()

    id: Mapped[int] = mapped_column(primary_key=True)
    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"))
    screening_id: Mapped[int] = mapped_column(ForeignKey("screenings.id"))
    row: Mapped[int]
    seat: Mapped[int]
    code: Mapped[str] = mapped_column(unique=True, default=lambda: uuid4().hex)
