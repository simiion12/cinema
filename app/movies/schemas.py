from pydantic import BaseModel, Field, ConfigDict


class MovieCreate(BaseModel):
    title: str = Field(min_length=1)
    genre: str = Field(min_length=1)
    minutes: int


class MovieRead(MovieCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
