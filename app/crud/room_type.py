
from sqlalchemy.orm import Session

from app.models.room_type import RoomType
from app.schemas.room_type import RoomTypeCreate, RoomTypeUpdate


# Create a new room type
def create_room_type(
    db: Session,
    room_type_data: RoomTypeCreate,
) -> RoomType:

    new_room_type = RoomType(
        name=room_type_data.name,
        description=room_type_data.description,
        capacity=room_type_data.capacity,
        base_price=room_type_data.base_price,
    )

    db.add(new_room_type)
    db.commit()
    db.refresh(new_room_type)

    return new_room_type


# Get room type by ID
def get_room_type_by_id(
    db: Session,
    room_type_id: int,
) -> RoomType | None:

    return (
        db.query(RoomType)
        .filter(RoomType.id == room_type_id)
        .first()
    )


# Get room type by name
def get_room_type_by_name(
    db: Session,
    name: str,
) -> RoomType | None:

    return (
        db.query(RoomType)
        .filter(RoomType.name == name)
        .first()
    )


# Get all room types
def get_room_types(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[RoomType]:

    return (
        db.query(RoomType)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update room type
def update_room_type(
    db: Session,
    room_type: RoomType,
    room_type_data: RoomTypeUpdate,
) -> RoomType:

    update_data = room_type_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(room_type, field, value)

    db.commit()
    db.refresh(room_type)

    return room_type


# Delete room type
def delete_room_type(
    db: Session,
    room_type: RoomType,
) -> None:

    db.delete(room_type)
    db.commit()
