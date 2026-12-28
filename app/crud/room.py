from sqlalchemy.orm import Session

from app.models.room import Room
from app.schemas.room import RoomCreate, RoomUpdate


# Create a new room
def create_room(db: Session, room_data: RoomCreate) -> Room:
    new_room = Room(
        room_number=room_data.room_number,
        room_type_id=room_data.room_type_id,
        floor=room_data.floor,
        description=room_data.description,
        status=room_data.status,
    )

    db.add(new_room)
    db.commit()
    db.refresh(new_room)

    return new_room


# Get room by ID
def get_room_by_id(db: Session, room_id: int) -> Room | None:
    return db.query(Room).filter(Room.id == room_id).first()


# Get room by room number
def get_room_by_number(db: Session, room_number: str) -> Room | None:
    return (
        db.query(Room)
        .filter(Room.room_number == room_number)
        .first()
    )


# Get all rooms
def get_rooms(db: Session, skip: int = 0, limit: int = 100) -> list[Room]:
    return db.query(Room).offset(skip).limit(limit).all()


# Get rooms by room type
def get_rooms_by_type(
    db: Session,
    room_type_id: int,
    skip: int = 0,
    limit: int = 100,
) -> list[Room]:
    return (
        db.query(Room)
        .filter(Room.room_type_id == room_type_id)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update room
def update_room(db: Session, room: Room, room_data: RoomUpdate) -> Room:
    update_data = room_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(room, field, value)

    db.commit()
    db.refresh(room)

    return room


# Delete room
def delete_room(db: Session, room: Room) -> None:
    db.delete(room)
    db.commit()