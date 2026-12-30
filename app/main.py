from fastapi import FastAPI

from app.core.config import settings
from app.movies.router import router as movies_router
from app.screenings.router import router as screenings_router
from app.purchases.router import router as purchases_router



app = FastAPI(title=settings.cinema_name)

app.include_router(movies_router)
app.include_router(screenings_router)
app.include_router(purchases_router)


@app.get("/")
def home():
    return {"environment": settings.environment}