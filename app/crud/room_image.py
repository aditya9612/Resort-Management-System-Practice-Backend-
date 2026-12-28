from sqlalchemy.orm import Session

from app.models.room_image import RoomImage
from app.schemas.room_image import RoomImageCreate, RoomImageUpdate


# Add a new image to a room
def create_room_image(
    db: Session,
    image_data: RoomImageCreate,
) -> RoomImage:

    new_image = RoomImage(
        room_id=image_data.room_id,
        image_url=image_data.image_url,
        caption=image_data.caption,
        is_primary=image_data.is_primary,
    )

    db.add(new_image)
    db.commit()
    db.refresh(new_image)

    return new_image


# Get image by ID
def get_room_image_by_id(
    db: Session,
    image_id: int,
) -> RoomImage | None:

    return (
        db.query(RoomImage)
        .filter(RoomImage.id == image_id)
        .first()
    )


# Get all images of a particular room
def get_room_images(
    db: Session,
    room_id: int,
) -> list[RoomImage]:

    return (
        db.query(RoomImage)
        .filter(RoomImage.room_id == room_id)
        .all()
    )


# Get all room images
def get_all_room_images(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[RoomImage]:

    return (
        db.query(RoomImage)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update room image information
def update_room_image(
    db: Session,
    image: RoomImage,
    image_data: RoomImageUpdate,
) -> RoomImage:

    update_data = image_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(image, field, value)

    db.commit()
    db.refresh(image)

    return image


# Delete room image
def delete_room_image(
    db: Session,
    image: RoomImage,
) -> None:

    db.delete(image)
    db.commit()