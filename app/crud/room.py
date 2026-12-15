from sqlalchemy.orm import Session

from app.models.room import Room
from app.models.room_type import RoomType
from app.schemas.room import RoomCreate, RoomUpdate


# 1. Create Room
def create_room(db: Session, room: RoomCreate):

    db_room_type = db.query(RoomType).filter(
        RoomType.name == room.room_type_name
    ).first()

    if db_room_type is None:
        return None

    db_room = Room(
        room_number=room.room_number,
        room_type_id=db_room_type.id,
        floor=room.floor,
        status=room.status,
        description=room.description
    )

    db.add(db_room)
    db.commit()
    db.refresh(db_room)

    return {
        "id": db_room.id,
        "room_number": db_room.room_number,
        "room_type_name": db_room_type.name,
        "floor": db_room.floor,
        "status": db_room.status,
        "description": db_room.description,
        "created_at": db_room.created_at,
        "updated_at": db_room.updated_at
    }


# 2. Get All Rooms
def get_all_rooms(db: Session):

    rooms = db.query(Room).all()

    room_list = []

    for room in rooms:

        db_room_type = db.query(RoomType).filter(
            RoomType.id == room.room_type_id
        ).first()

        room_data = {
            "id": room.id,
            "room_number": room.room_number,
            "room_type_name": db_room_type.name,
            "floor": room.floor,
            "status": room.status,
            "description": room.description,
            "created_at": room.created_at,
            "updated_at": room.updated_at
        }

        room_list.append(room_data)

    return room_list


# 3. Get Room By ID
def get_room_by_id(db: Session, room_id: int):

    db_room = db.query(Room).filter(
        Room.id == room_id
    ).first()

    if db_room is None:
        return None

    db_room_type = db.query(RoomType).filter(
        RoomType.id == db_room.room_type_id
    ).first()

    return {
        "id": db_room.id,
        "room_number": db_room.room_number,
        "room_type_name": db_room_type.name,
        "floor": db_room.floor,
        "status": db_room.status,
        "description": db_room.description,
        "created_at": db_room.created_at,
        "updated_at": db_room.updated_at
    }

# Get Room By Number
def get_room_by_number(db: Session, room_number: str):

    db_room = db.query(Room).filter(
        Room.room_number == room_number
    ).first()

    if db_room is None:
        return None

    db_room_type = db.query(RoomType).filter(
        RoomType.id == db_room.room_type_id
    ).first()

    return {
        "id": db_room.id,
        "room_number": db_room.room_number,
        "room_type_name": db_room_type.name,
        "floor": db_room.floor,
        "status": db_room.status,
        "description": db_room.description,
        "created_at": db_room.created_at,
        "updated_at": db_room.updated_at
    }
# 4. Update Room
def update_room(db: Session, db_room: Room, room: RoomUpdate):

    if room.room_number is not None:
        db_room.room_number = room.room_number

    if room.room_type_name is not None:

        db_room_type = db.query(RoomType).filter(
            RoomType.name == room.room_type_name
        ).first()

        if db_room_type is None:
            return None

        db_room.room_type_id = db_room_type.id

    if room.floor is not None:
        db_room.floor = room.floor

    if room.status is not None:
        db_room.status = room.status

    if room.description is not None:
        db_room.description = room.description

    db.commit()
    db.refresh(db_room)

    db_room_type = db.query(RoomType).filter(
        RoomType.id == db_room.room_type_id
    ).first()

    return {
        "id": db_room.id,
        "room_number": db_room.room_number,
        "room_type_name": db_room_type.name,
        "floor": db_room.floor,
        "status": db_room.status,
        "description": db_room.description,
        "created_at": db_room.created_at,
        "updated_at": db_room.updated_at
    }


# 5. Delete Room
def delete_room(db: Session, db_room: Room):

    db.delete(db_room)
    db.commit()

    return True