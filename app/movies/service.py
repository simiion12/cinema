from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models import Movie
from app.movies.schemas import MovieCreate


def list_movies(db: Session):
    query = select(Movie).order_by(Movie.id)
    return db.scalars(query).all()

def get_movie(db: Session, movie_id: int):
    movie = db.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

def create_movie(db: Session, movie: MovieCreate):
    movie = Movie(**movie.model_dump())
    db.add(movie)
    db.commit()
    return movie

def delete_movie(db: Session, movie_id: int):
    db.delete(get_movie(db, movie_id))
    try:
        db.commit()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Movie with id {movie_id} error while deleting {e}")
