from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.depends import get_db, get_current_admin
from app.models.user import User

from app.schemas.room_type import (
    RoomTypeCreate,
    RoomTypeUpdate,
    RoomTypeResponse,
    RoomTypeAmenityAssign
)

from app.curd import room_type


router = APIRouter(
    prefix="/room-types",
    tags=["Room Types"],
    dependencies=[Depends(get_current_admin)]
)

@router.post("/", response_model=RoomTypeResponse)
def create_room_type_api(
    room_type_data: RoomTypeCreate,
    db: Session = Depends(get_db)
):
    return room_type.create_room_type(db, room_type_data)

@router.get("/", response_model=list[RoomTypeResponse])
def get_all_room_types_api(
    db: Session = Depends(get_db)
):
    return room_type.get_all_room_types(db)


@router.get("/{room_type_id}", response_model=RoomTypeResponse)
def get_room_type_by_id_api(
    room_type_id: int,
    db: Session = Depends(get_db)
):
    db_room_type = room_type.get_room_type_by_id(db, room_type_id)

    if db_room_type is None:
        raise HTTPException(
            status_code=404,
            detail="Room Type not found"
        )

    return db_room_type

@router.put("/{room_type_id}", response_model=RoomTypeResponse)
def update_room_type_api(
    room_type_id: int,
    room_type_data: RoomTypeUpdate,
    db: Session = Depends(get_db)
):
    db_room_type = room_type.get_room_type_by_id(db, room_type_id)

    if db_room_type is None:
        raise HTTPException(
            status_code=404,
            detail="Room Type not found"
        )

    return room_type.update_room_type(
        db, db_room_type, room_type_data
    )

@router.delete("/{room_type_id}")
def delete_room_type_api(
    room_type_id: int,
    db: Session = Depends(get_db)
):
    db_room_type = room_type.get_room_type_by_id(db, room_type_id)

    if db_room_type is None:
        raise HTTPException(
            status_code=404,
            detail="Room Type not found"
        )

    room_type.delete_room_type(db, db_room_type)

    return {
        "message": "Room Type deleted successfully"
    }

@router.put("/{room_type_id}/amenities")
def assign_amenities_to_room_type_api(
    room_type_id: int,
    amenity_data: RoomTypeAmenityAssign,
    db: Session = Depends(get_db)
):
    db_room_type = room_type.assign_amenities_to_room_type(
        db,
        room_type_id,
        amenity_data
    )

    if db_room_type is None:
        raise HTTPException(
            status_code=404,
            detail="Room Type or Amenity not found or Amenity is inactive"
        )

    return {
        "message": "Amenities assigned successfully",
        "room_type_name": db_room_type.name,
        "amenities": [
            amenity.name for amenity in db_room_type.amenities
        ]
    }

@router.get("/{room_type_id}/amenities")
def get_amenities_by_room_type_api(
    room_type_id: int,
    db: Session = Depends(get_db)
):
    amenities_data = room_type.get_amenities_by_room_type(
        db,
        room_type_id
    )

    if amenities_data is None:
        raise HTTPException(
            status_code=404,
            detail="Room Type not found"
        )

    return amenities_data
