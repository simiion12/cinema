from fastapi import APIRouter

from app.core.database import DbSession
from app.purchases import service
from app.purchases.schemas import PurchaseRead, PurchaseCreate

router = APIRouter(prefix="/purchases", tags=["purchases"])


@router.post("", response_model=PurchaseRead, status_code=201)
def create_purchase(db: DbSession, purchase: PurchaseCreate):
    new_purchase = service.create_purchase(db, purchase)
    return new_purchase

