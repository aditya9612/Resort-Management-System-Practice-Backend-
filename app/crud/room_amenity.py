from sqlalchemy.orm import Session

from app.models.room_amenity import RoomAmenity
from app.schemas.room_amenity import RoomAmenityCreate


# Assign an amenity to a room
def create_room_amenity(
    db: Session,
    room_amenity_data: RoomAmenityCreate,
) -> RoomAmenity:

    new_room_amenity = RoomAmenity(
        room_id=room_amenity_data.room_id,
        amenity_id=room_amenity_data.amenity_id,
    )

    db.add(new_room_amenity)
    db.commit()
    db.refresh(new_room_amenity)

    return new_room_amenity


# Get room-amenity relationship by ID
def get_room_amenity_by_id(
    db: Session,
    room_amenity_id: int,
) -> RoomAmenity | None:

    return (
        db.query(RoomAmenity)
        .filter(RoomAmenity.id == room_amenity_id)
        .first()
    )


# Get all amenities assigned to a room
def get_amenities_by_room(
    db: Session,
    room_id: int,
) -> list[RoomAmenity]:

    return (
        db.query(RoomAmenity)
        .filter(RoomAmenity.room_id == room_id)
        .all()
    )


# Get all rooms assigned to an amenity
def get_rooms_by_amenity(
    db: Session,
    amenity_id: int,
) -> list[RoomAmenity]:

    return (
        db.query(RoomAmenity)
        .filter(RoomAmenity.amenity_id == amenity_id)
        .all()
    )


# Get all room-amenity relationships
def get_room_amenities(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[RoomAmenity]:

    return (
        db.query(RoomAmenity)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Remove an amenity assignment from a room
def delete_room_amenity(
    db: Session,
    room_amenity: RoomAmenity,
) -> None:

    db.delete(room_amenity)
    db.commit()