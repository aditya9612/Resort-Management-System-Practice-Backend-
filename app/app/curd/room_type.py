
from sqlalchemy.orm import Session
from sqlalchemy.orm import relationship
from app.models.room_type import RoomType
from app.schemas.room_type import RoomTypeCreate, RoomTypeUpdate
from app.models.amenity import Amenity
from app.schemas.room_type import RoomTypeAmenityAssign

# 1. Create Room Type
def create_room_type(db: Session, room_type: RoomTypeCreate):

    db_room_type = RoomType(
        name=room_type.name,
        description=room_type.description,
        base_price=room_type.base_price,
        capacity=room_type.capacity
    )

    db.add(db_room_type)
    db.commit()
    db.refresh(db_room_type)

    return db_room_type


# 2. Get All Room Types
def get_all_room_types(db: Session):

    return db.query(RoomType).all()


# 3. Get Room Type By ID
def get_room_type_by_id(db: Session, room_type_id: int):

    return db.query(RoomType).filter(
        RoomType.id == room_type_id
    ).first()


# 4. Update Room Type
def update_room_type(db: Session, db_room_type: RoomType, room_type: RoomTypeUpdate):

    if room_type.name is not None:
        db_room_type.name = room_type.name

    if room_type.description is not None:
        db_room_type.description = room_type.description

    if room_type.base_price is not None:
        db_room_type.base_price = room_type.base_price

    if room_type.capacity is not None:
        db_room_type.capacity = room_type.capacity

    if room_type.status is not None:
        db_room_type.status = room_type.status

    db.commit()
    db.refresh(db_room_type)

    return db_room_type


# 5. Delete Room Type
def delete_room_type(db: Session, db_room_type: RoomType):

    db.delete(db_room_type)
    db.commit()

    return True

def assign_amenities_to_room_type(
    db: Session,
    room_type_id: int,
    amenity_data: RoomTypeAmenityAssign
):
    db_room_type = db.query(RoomType).filter(
        RoomType.id == room_type_id
    ).first()

    if db_room_type is None:
        return None

    amenity_list = []

    for amenity_name in amenity_data.amenity_names:
        db_amenity = db.query(Amenity).filter(
            Amenity.name == amenity_name,
            Amenity.status == True
        ).first()

        if db_amenity is None:
            return None

        amenity_list.append(db_amenity)

    db_room_type.amenities = amenity_list

    db.commit()
    db.refresh(db_room_type)

    return db_room_type

def get_amenities_by_room_type(db: Session, room_type_id: int):

    db_room_type = db.query(RoomType).filter(
        RoomType.id == room_type_id
    ).first()

    if db_room_type is None:
        return None

    amenity_names = []

    for amenity in db_room_type.amenities:
        amenity_names.append(amenity.name)

    return {
        "room_type_name": db_room_type.name,
        "amenities": amenity_names
    }
