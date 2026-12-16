from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.room import Room
from app.models.room_type import RoomType
from app.schemas.room import RoomCreate, RoomUpdate


def _format_room_response(db_room: Room, room_type_name: str):
    return {
        "id": db_room.id,
        "room_number": db_room.room_number,
        "room_type_name": room_type_name,
        "floor": db_room.floor,
        "status": db_room.status,
        "description": db_room.description,
        "created_at": db_room.created_at,
        "updated_at": db_room.updated_at,
    }


# CREATE ROOM
def create_room(db: Session, room: RoomCreate):
    # Support room_type_name-based creation (hotel management module)
    if getattr(room, "room_type_name", None):
        db_room_type = db.query(RoomType).filter(
            RoomType.name == room.room_type_name
        ).first()

        if db_room_type is None:
            return None

        db_room = Room(
            room_number=room.room_number,
            room_type_id=db_room_type.id,
            room_type=db_room_type.name,
            floor=room.floor if room.floor is not None else room.floor_number,
            floor_number=room.floor if room.floor is not None else room.floor_number,
            status=room.status,
            description=room.description,
        )

        db.add(db_room)
        db.commit()
        db.refresh(db_room)

        return _format_room_response(db_room, db_room_type.name)

    # Support direct RoomCreate creation (resort operations module)
    existing_room = db.query(Room).filter(
        Room.room_number == room.room_number
    ).first()

    if existing_room:
        raise HTTPException(
            status_code=409,
            detail="Room number already exists",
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
            detail="Room number already exists",
        )


# GET ALL ROOMS (paginated ORM list)
def get_rooms(
    db: Session,
    skip: int = 0,
    limit: int = 100,
):
    return (
        db.query(Room)
        .offset(skip)
        .limit(limit)
        .all()
    )


# GET ALL ROOMS (with room_type_name mapping)
def get_all_rooms(db: Session):
    rooms = db.query(Room).all()
    room_list = []

    for room in rooms:
        db_room_type = (
            db.query(RoomType)
            .filter(RoomType.id == room.room_type_id)
            .first()
            if room.room_type_id is not None
            else None
        )
        type_name = db_room_type.name if db_room_type else room.room_type
        room_list.append(_format_room_response(room, type_name))

    return room_list


# GET ROOM BY ID (ORM)
def get_room(
    db: Session,
    room_id: int,
):
    return (
        db.query(Room)
        .filter(Room.id == room_id)
        .first()
    )


# GET ROOM BY ID (dict with room_type_name)
def get_room_by_id(db: Session, room_id: int):
    db_room = db.query(Room).filter(Room.id == room_id).first()
    if db_room is None:
        return None

    db_room_type = (
        db.query(RoomType)
        .filter(RoomType.id == db_room.room_type_id)
        .first()
        if db_room.room_type_id is not None
        else None
    )
    type_name = db_room_type.name if db_room_type else db_room.room_type
    return _format_room_response(db_room, type_name)


# GET ROOM BY NUMBER (dict with room_type_name)
def get_room_by_number(db: Session, room_number: str):
    db_room = db.query(Room).filter(Room.room_number == room_number).first()
    if db_room is None:
        return None

    db_room_type = (
        db.query(RoomType)
        .filter(RoomType.id == db_room.room_type_id)
        .first()
        if db_room.room_type_id is not None
        else None
    )
    type_name = db_room_type.name if db_room_type else db_room.room_type
    return _format_room_response(db_room, type_name)


# UPDATE ROOM (supports both room_id: int and db_room: Room)
def update_room(
    db: Session,
    room_or_id: int | Room,
    room_data: RoomUpdate,
):
    if isinstance(room_or_id, int):
        db_room = get_room(db, room_or_id)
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
                detail="Room number already exists",
            )

    db_room = room_or_id
    if db_room is None:
        return None

    if room_data.room_number is not None:
        db_room.room_number = room_data.room_number

    if room_data.room_type_name is not None:
        db_room_type = db.query(RoomType).filter(
            RoomType.name == room_data.room_type_name
        ).first()

        if db_room_type is None:
            return None

        db_room.room_type_id = db_room_type.id
        db_room.room_type = db_room_type.name

    if room_data.floor is not None:
        db_room.floor = room_data.floor

    if room_data.status is not None:
        db_room.status = room_data.status

    if room_data.description is not None:
        db_room.description = room_data.description

    db.commit()
    db.refresh(db_room)

    db_room_type = (
        db.query(RoomType)
        .filter(RoomType.id == db_room.room_type_id)
        .first()
        if db_room.room_type_id is not None
        else None
    )
    type_name = db_room_type.name if db_room_type else db_room.room_type
    return _format_room_response(db_room, type_name)


# DELETE ROOM (supports both room_id: int and db_room: Room)
def delete_room(
    db: Session,
    room_or_id: int | Room,
):
    if isinstance(room_or_id, int):
        db_room = get_room(db, room_or_id)
        if db_room is None:
            return None

        db.delete(db_room)
        db.commit()
        return db_room

    db_room = room_or_id
    db.delete(db_room)
    db.commit()
    return True
