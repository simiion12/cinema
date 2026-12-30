from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from app.core.config import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)

def get_db():
    with Session(engine) as db:
        yield db

DbSession = Annotated[Session, Depends(get_db)]