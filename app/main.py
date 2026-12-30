from fastapi import FastAPI

from app.core.config import settings
from app.movies.router import router as movies_router

app = FastAPI(title=settings.cinema_name)

app.include_router(movies_router)

@app.get("/")
def home():
    return {"environment": settings.environment}