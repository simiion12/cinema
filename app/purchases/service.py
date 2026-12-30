from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Ticket, Purchase
from app.purchases.schemas import PurchaseCreate
from app.screenings.service import get_screening


def create_purchase(db: Session, purchase: PurchaseCreate):
    screening = get_screening(db, purchase.screening_id)
    hall = screening.hall
    tickets = []

    for place in purchase.seats:
        if place.row > hall.row or place.seat > hall.seats_per_row:
            raise HTTPException(status_code=404, detail="No such place exists")
        tickets.append(
            Ticket(screening_id=screening.screening_id, row=place.row, seat=place.seat)
        )

    new_purchase = Purchase(
        email=purchase.email,
        total=screening.price * len(tickets),
        tickets=tickets,
    )
    db.add(new_purchase)
    try:
        db.commit()
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Seats taken")
    return new_purchase


