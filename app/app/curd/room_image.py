
from sqlalchemy.orm import Session

from app.models.room import Room
from app.models.room_image import RoomImage
from app.schemas.room_image import RoomImageCreate, RoomImageUpdate


def create_room_image(db: Session, image_data: RoomImageCreate):

    db_room = db.query(Room).filter(
        Room.room_number == image_data.room_number
    ).first()

    if db_room is None:
        return None

    if image_data.is_primary:
        old_images = db.query(RoomImage).filter(
            RoomImage.room_id == db_room.id,
            RoomImage.is_primary == True
        ).all()

        for old_image in old_images:
            old_image.is_primary = False

    db_image = RoomImage(
        room_id=db_room.id,
        image_url=image_data.image_url,
        is_primary=image_data.is_primary
    )

    db.add(db_image)
    db.commit()
    db.refresh(db_image)

    return db_image


def get_all_room_images(db: Session):
    return db.query(RoomImage).all()


def get_room_images_by_room_number(db: Session, room_number: str):

    db_room = db.query(Room).filter(
        Room.room_number == room_number
    ).first()

    if db_room is None:
        return None

    return db.query(RoomImage).filter(
        RoomImage.room_id == db_room.id
    ).all()


def get_room_image_by_id(db: Session, image_id: int):
    return db.query(RoomImage).filter(
        RoomImage.id == image_id
    ).first()


def update_room_image(
    db: Session,
    db_image: RoomImage,
    image_data: RoomImageUpdate
):

    # If new image is primary, remove primary status from other images
    if image_data.is_primary is True:

        old_images = db.query(RoomImage).filter(
            RoomImage.room_id == db_image.room_id,
            RoomImage.is_primary == True,
            RoomImage.id != db_image.id
        ).all()

        for old_image in old_images:
            old_image.is_primary = False

    # Update Image URL
    if image_data.image_url is not None:
        db_image.image_url = image_data.image_url

    # Update Primary Status
    if image_data.is_primary is not None:
        db_image.is_primary = image_data.is_primary

    db.commit()
    db.refresh(db_image)

    return db_image


def delete_room_image(db: Session, db_image: RoomImage):

    db.delete(db_image)
    db.commit()

    return True
