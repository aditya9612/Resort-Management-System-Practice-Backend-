from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.depends import get_db, get_current_admin
from app.schemas.room import RoomCreate, RoomUpdate, RoomResponse
from app.curd import room
from app.models.room import Room

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"],
    dependencies=[Depends(get_current_admin)]
)


# Create Room
@router.post("/", response_model=RoomResponse)
def create_room_api(
    room_data: RoomCreate,
    db: Session = Depends(get_db)
):
    db_room = room.create_room(db, room_data)

    if db_room is None:
        raise HTTPException(status_code=404, detail="Room Type not found")

    return db_room


# Get All Rooms
@router.get("/", response_model=list[RoomResponse])
def get_all_rooms_api(db: Session = Depends(get_db)):
    return room.get_all_rooms(db)


# Get Room By Number
@router.get("/number/{room_number}", response_model=RoomResponse)
def get_room_by_number_api(
    room_number: str,
    db: Session = Depends(get_db)
):
    db_room = room.get_room_by_number(db, room_number)

    if db_room is None:
        raise HTTPException(status_code=404, detail="Room not found")

    return db_room


# Get Room By ID
@router.get("/{room_id}", response_model=RoomResponse)
def get_room_by_id_api(
    room_id: int,
    db: Session = Depends(get_db)
):
    db_room = room.get_room_by_id(db, room_id)

    if db_room is None:
        raise HTTPException(status_code=404, detail="Room not found")

    return db_room


# Update Room
@router.put("/{room_id}", response_model=RoomResponse)
def update_room_api(
    room_id: int,
    room_data: RoomUpdate,
    db: Session = Depends(get_db)
):
    db_room = db.query(Room).filter(Room.id == room_id).first()

    if db_room is None:
        raise HTTPException(status_code=404, detail="Room not found")

    updated_room = room.update_room(db, db_room, room_data)

    if updated_room is None:
        raise HTTPException(status_code=404, detail="Room Type not found")

    return updated_room


# Delete Room
@router.delete("/{room_id}")
def delete_room_api(
    room_id: int,
    db: Session = Depends(get_db)
):
    db_room = db.query(Room).filter(Room.id == room_id).first()

    if db_room is None:
        raise HTTPException(status_code=404, detail="Room not found")

    room.delete_room(db, db_room)

    return {"message": "Room deleted successfully"}