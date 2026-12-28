
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import room as room_crud
from app.models.room_type import RoomType
from app.schemas.room import (
    RoomCreate,
    RoomUpdate,
    RoomResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"],
)


# Create a new room (Admin only)
@router.post(
    "/",
    response_model=RoomResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_room(
    room_data: RoomCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    # Check whether room number already exists
    existing_room = room_crud.get_room_by_number(
        db,
        room_data.room_number,
    )

    if existing_room:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Room number already exists",
        )

    # Check whether room type exists
    existing_room_type = (
        db.query(RoomType)
        .filter(RoomType.id == room_data.room_type_id)
        .first()
    )

    if not existing_room_type:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room type not found",
        )

    return room_crud.create_room(db, room_data)


# Get all rooms (Admin only)
@router.get("/", response_model=list[RoomResponse])
def get_rooms(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return room_crud.get_rooms(db, skip, limit)


# Get room by room number (Admin only)
# Static routes must be declared before dynamic ID route
@router.get("/by-number/{room_number}", response_model=RoomResponse)
def get_room_by_number(
    room_number: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room = room_crud.get_room_by_number(db, room_number)

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )

    return room


# Get rooms by room type (Admin only)
@router.get("/by-type/{room_type_id}", response_model=list[RoomResponse])
def get_rooms_by_type(
    room_type_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    # Check whether room type exists
    existing_room_type = (
        db.query(RoomType)
        .filter(RoomType.id == room_type_id)
        .first()
    )

    if not existing_room_type:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room type not found",
        )

    return room_crud.get_rooms_by_type(
        db,
        room_type_id,
        skip,
        limit,
    )


# Get room by ID (Admin only)
@router.get("/{room_id}", response_model=RoomResponse)
def get_room_by_id(
    room_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room = room_crud.get_room_by_id(db, room_id)

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )

    return room


# Update room (Admin only)
@router.put("/{room_id}", response_model=RoomResponse)
def update_room(
    room_id: int,
    room_data: RoomUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room = room_crud.get_room_by_id(db, room_id)

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )

    # Check duplicate room number
    if room_data.room_number is not None:
        existing_room = room_crud.get_room_by_number(
            db,
            room_data.room_number,
        )

        if existing_room and existing_room.id != room_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Room number already exists",
            )

    # Check whether new room type exists
    if room_data.room_type_id is not None:
        existing_room_type = (
            db.query(RoomType)
            .filter(RoomType.id == room_data.room_type_id)
            .first()
        )

        if not existing_room_type:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Room type not found",
            )

    return room_crud.update_room(db, room, room_data)


# Delete room (Admin only)
@router.delete(
    "/{room_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_room(
    room_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room = room_crud.get_room_by_id(db, room_id)

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )

    room_crud.delete_room(db, room)

    return None
