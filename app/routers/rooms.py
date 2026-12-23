from datetime import date
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.room import Room
from app.schemas.room import RoomCreate, RoomOut
from app.repositories.booking_repository import room_has_overlap

router = APIRouter(prefix="/api/v1/rooms", tags=["Rooms"])

@router.post("", response_model=RoomOut, status_code=201)
def create_room(payload: RoomCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Room).where(Room.room_number == payload.room_number)):
        raise HTTPException(status_code=409, detail="Room number already exists")
    room = Room(**payload.model_dump())
    db.add(room); db.commit(); db.refresh(room)
    return room

@router.get("", response_model=list[RoomOut])
def list_rooms(db: Session = Depends(get_db)):
    return db.scalars(select(Room).order_by(Room.id)).all()

@router.get("/availability", response_model=list[RoomOut])
def room_availability(
    check_in: date = Query(...),
    check_out: date = Query(...),
    guests: int = Query(default=1, ge=1),
    db: Session = Depends(get_db)
):
    if check_out <= check_in:
        raise HTTPException(status_code=400, detail="check_out must be later than check_in")
    rooms = db.scalars(select(Room).where(Room.is_active == True, Room.capacity >= guests)).all()
    return [room for room in rooms if not room_has_overlap(db, room.id, check_in, check_out)]
