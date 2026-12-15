
from sqlalchemy.orm import Session

from app.models.room import Room
from app.models.room_type import RoomType
from app.models.amenity import Amenity
from app.models.room_image import RoomImage


# Search Room By Room Number
def search_room_by_number(db: Session, room_number: str):

    db_room = db.query(Room).filter(
        Room.room_number == room_number
    ).first()

    if db_room is None:
        return None

    db_room_type = db.query(RoomType).filter(
        RoomType.id == db_room.room_type_id
    ).first()

    amenity_names = []

    for amenity in db_room_type.amenities:
        if amenity.status:
            amenity_names.append(amenity.name)

    db_images = db.query(RoomImage).filter(
        RoomImage.room_id == db_room.id
    ).all()

    image_list = []

    for image in db_images:
        image_list.append({
            "image_url": image.image_url,
            "is_primary": image.is_primary
        })

    return {
        "room_number": db_room.room_number,
        "floor": db_room.floor,
        "room_type": db_room_type.name,
        "base_price": float(db_room_type.base_price),
        "capacity": db_room_type.capacity,
        "status": db_room.status,
        "description": db_room.description,
        "amenities": amenity_names,
        "images": image_list
    }


# Search Rooms By Room Type
def search_rooms_by_type(db: Session, room_type_name: str):

    db_room_type = db.query(RoomType).filter(
        RoomType.name == room_type_name
    ).first()

    if db_room_type is None:
        return None

    amenity_names = []

    for amenity in db_room_type.amenities:
        if amenity.status:
            amenity_names.append(amenity.name)

    db_rooms = db.query(Room).filter(
        Room.room_type_id == db_room_type.id
    ).all()

    room_list = []

    for room in db_rooms:

        db_images = db.query(RoomImage).filter(
            RoomImage.room_id == room.id
        ).all()

        image_list = []

        for image in db_images:
            image_list.append({
                "image_url": image.image_url,
                "is_primary": image.is_primary
            })

        room_list.append({
            "room_number": room.room_number,
            "floor": room.floor,
            "status": room.status,
            "description": room.description,
            "images": image_list
        })

    return {
        "room_type": db_room_type.name,
        "base_price": float(db_room_type.base_price),
        "capacity": db_room_type.capacity,
        "description": db_room_type.description,
        "amenities": amenity_names,
        "rooms": room_list
    }
