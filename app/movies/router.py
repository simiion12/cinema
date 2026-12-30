from fastapi import APIRouter

from app.core.database import DbSession
from app.movies.schemas import MovieRead, MovieCreate
from app.movies import service


router = APIRouter(prefix="/movies", tags=["movies"])

@router.get("", response_model=list[MovieRead])
def get_movies(db: DbSession):
    return service.list_movies(db=db)


@router.get("/{movie_id}", response_model=MovieRead)
def get_movie(db: DbSession, movie_id: int):
    return service.get_movie(db=db, movie_id=movie_id)

@router.post("/", response_model=MovieRead, status_code=201)
def create_movie(db: DbSession, movie: MovieCreate):
    return service.create_movie(db=db, movie=movie)

@router.delete("/{movie_id}", status_code=204)
def delete_movie(db: DbSession, movie_id: int):
    service.delete_movie(db=db, movie_id=movie_id)