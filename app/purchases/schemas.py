from pydantic import BaseModel, ConfigDict, Field, EmailStr


class Seat(BaseModel):
    row: int
    seat: int


class PurchaseCreate(BaseModel):
    screening_id: int
    email: EmailStr
    seats: list[Seat] = Field(min_length=1, max_length=5)


class TicketRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    code: str


class PurchaseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    total: str
    status: str
    tickets: list[TicketRead]
