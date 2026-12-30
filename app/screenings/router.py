from fastapi import APIRouter

from app.core.database import DbSession
from app.screenings.schemas import ScreeningRead, ScreeningCreate
from app.screenings import service

router = APIRouter(prefix="/screenings", tags=["screenings"])

@router.get("", response_model=list[ScreeningRead])
def get_screenings(db: DbSession):
    return service.list_screenings(db=db)

@router.get("/{screening_id}", response_model=list[ScreeningRead])
def get_screening(db: DbSession, screening_id: int):
    return service.get_screening(db=db, screening_id=screening_id)

@router.post("/", response_model=ScreeningRead, status_code=201)
def create_screening(db: DbSession, screening: ScreeningCreate):
    return service.create_screening(db=db, screening=screening)