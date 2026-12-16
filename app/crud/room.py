
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.models.room import Room
from app.schemas.room import RoomCreate, RoomUpdate


# CREATE ROOM
def create_room(db: Session, room: RoomCreate):
    existing_room = db.query(Room).filter(
        Room.room_number == room.room_number
    ).first()

    if existing_room:
        raise HTTPException(
            status_code=409,
            detail="Room number already exists"
        )

    db_room = Room(**room.model_dump())

    try:
        db.add(db_room)
        db.commit()
        db.refresh(db_room)
        return db_room
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Room number already exists"
        )


# GET ALL ROOMS
def get_rooms(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Room).offset(skip).limit(limit).all()


def get_all_rooms(db: Session):
    return db.query(Room).all()


# GET ROOM BY ID
def get_room(db: Session, room_id: int):
    return db.query(Room).filter(Room.id == room_id).first()


def get_room_by_id(db: Session, room_id: int):
    return get_room(db, room_id)


# GET ROOM BY NUMBER
def get_room_by_number(db: Session, room_number: str):
    return db.query(Room).filter(
        Room.room_number == room_number
    ).first()


# UPDATE ROOM
def update_room(db: Session, room_id: int, room_data: RoomUpdate):
    db_room = get_room(db, room_id)

    if db_room is None:
        return None

    update_data = room_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_room, key, value)

    try:
        db.commit()
        db.refresh(db_room)
        return db_room
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Room number already exists"
        )


# DELETE ROOM
def delete_room(db: Session, room_id: int):
    db_room = get_room(db, room_id)

    if db_room is None:
        return None

    db.delete(db_room)
    db.commit()
    return True
