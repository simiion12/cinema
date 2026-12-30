from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models import Screening, Hall
from app.movies.service import get_movie
from app.screenings.schemas import ScreeningCreate


def list_screenings(db: Session):
    query = select(Screening).order_by(Screening.starts_at.desc())
    return db.scalars(query).all()

def get_screening(db: Session, screening_id: int):
    screening = db.get(Screening, screening_id)
    if screening is None:
        raise HTTPException(status_code=404, detail="Screening not found")
    return screening

def create_screening(db: Session, screening: ScreeningCreate):
    get_movie(db, screening.movie_id)
    if db.get(Hall, screening.hall_id) is None:
        raise HTTPException(status_code=404, detail="Hall not found")
    screening = Screening(**screening.model_dump())
    db.add(screening)
    try:
        db.commit()
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Hall already exists / busy")
    return screening

