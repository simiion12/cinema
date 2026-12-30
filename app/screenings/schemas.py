from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class ScreeningCreate(BaseModel):
    movie_id: int
    hall_id: int
    starts_at: datetime
    price: int = Field(gt=0)


class ScreeningRead(ScreeningCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
