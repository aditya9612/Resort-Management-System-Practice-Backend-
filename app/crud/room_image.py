
from sqlalchemy.orm import Session

from app.models.room_image import RoomImage


def create_room_image(db: Session, data: dict):
    room_image = RoomImage(**data)
    db.add(room_image)
    db.commit()
    db.refresh(room_image)
    return room_image


def get_room_images(db: Session, room_id: int):
    return db.query(RoomImage).filter(
        RoomImage.room_id == room_id
    ).all()


def get_room_image(db: Session, image_id: int):
    return db.query(RoomImage).filter(
        RoomImage.id == image_id
    ).first()


def delete_room_image(db: Session, image_id: int):
    room_image = get_room_image(db, image_id)

    if room_image is None:
        return False

    db.delete(room_image)
    db.commit()
    return True
