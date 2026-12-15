<<<<<<< HEAD

from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.room import Room
from app.models.booking import Booking
from app.schemas.room import RoomCreate, RoomOut
from app.repositories.booking_repository import room_has_overlap


router = APIRouter(prefix="/api/v1/rooms", tags=["Rooms"])


# Create Room
@router.post("", response_model=RoomOut, status_code=201)
def create_room(
    payload: RoomCreate,
    db: Session = Depends(get_db)
):
    existing = db.scalar(
        select(Room).where(Room.room_number == payload.room_number)
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Room number already exists"
        )

    room = Room(**payload.model_dump())

    db.add(room)
    db.commit()
    db.refresh(room)

    return room


# Get All Rooms
@router.get("", response_model=list[RoomOut])
def list_rooms(db: Session = Depends(get_db)):
    return db.scalars(
        select(Room).order_by(Room.id)
    ).all()


# Check Room Availability
=======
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

>>>>>>> origin/yukta1
@router.get("/availability", response_model=list[RoomOut])
def room_availability(
    check_in: date = Query(...),
    check_out: date = Query(...),
    guests: int = Query(default=1, ge=1),
    db: Session = Depends(get_db)
):
    if check_out <= check_in:
<<<<<<< HEAD
        raise HTTPException(
            status_code=400,
            detail="Invalid dates"
        )

    rooms = db.scalars(
        select(Room).where(
            Room.is_active == True,
            Room.capacity >= guests
        )
    ).all()

    return [
        room for room in rooms
        if not room_has_overlap(
            db,
            room.id,
            check_in,
            check_out
        )
    ]


# Get Floor Summary
@router.get("/floors")
def get_floor_summary(db: Session = Depends(get_db)):
    results = db.execute(
        select(
            Room.floor_number,
            func.count(Room.id).label("total_rooms")
        )
        .where(Room.is_active == True)
        .group_by(Room.floor_number)
        .order_by(Room.floor_number)
    ).all()

    return [
        {
            "floor_number": row.floor_number,
            "total_rooms": row.total_rooms
        }
        for row in results
    ]


# Get Room Summary
@router.get("/summary")
def get_room_summary(db: Session = Depends(get_db)):

    total = db.scalar(
        select(func.count(Room.id)).where(
            Room.is_active == True
        )
    ) or 0

    booked = db.scalar(
        select(func.count(func.distinct(Booking.room_id)))
        .join(Room, Booking.room_id == Room.id)
        .where(
            Room.is_active == True,
            Booking.status.notin_([
                "CANCELLED",
                "CHECKED_OUT"
            ])
        )
    ) or 0

    return {
        "total_rooms": total,
        "rooms_with_active_bookings": booked,
        "rooms_without_active_bookings": total - booked
    }


# Get Room By ID
@router.get("/{room_id}", response_model=RoomOut)
def get_room(
    room_id: int,
    db: Session = Depends(get_db)
):
    room = db.get(Room, room_id)

    if not room:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    return room
=======
        raise HTTPException(status_code=400, detail="check_out must be later than check_in")
    rooms = db.scalars(select(Room).where(Room.is_active == True, Room.capacity >= guests)).all()
    return [room for room in rooms if not room_has_overlap(db, room.id, check_in, check_out)]
>>>>>>> origin/yukta1
