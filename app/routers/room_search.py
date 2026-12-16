
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.room import Room

router = APIRouter(prefix="/room-search", tags=["Room Search"])


@router.get("/")
def search_rooms(
    room_type: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    capacity: int | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Room)

    if room_type:
        query = query.filter(Room.room_type == room_type)

    if min_price is not None:
        query = query.filter(Room.price >= min_price)

    if max_price is not None:
        query = query.filter(Room.price <= max_price)

    if capacity is not None:
        query = query.filter(Room.capacity >= capacity)

    return query.all()
