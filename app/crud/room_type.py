
from sqlalchemy.orm import Session
from app.models.room_type import RoomType


def create_room_type(db: Session, data: dict):
    room_type = RoomType(**data)
    db.add(room_type)
    db.commit()
    db.refresh(room_type)
    return room_type


def get_all_room_types(db: Session):
    return db.query(RoomType).all()


def get_room_type(db: Session, room_type_id: int):
    return db.query(RoomType).filter(
        RoomType.id == room_type_id
    ).first()


def update_room_type(db: Session, room_type_id: int, data: dict):
    room_type = get_room_type(db, room_type_id)

    if room_type is None:
        return None

    for key, value in data.items():
        setattr(room_type, key, value)

    db.commit()
    db.refresh(room_type)
    return room_type


def delete_room_type(db: Session, room_type_id: int):
    room_type = get_room_type(db, room_type_id)

    if room_type is None:
        return False

    db.delete(room_type)
    db.commit()
    return True
