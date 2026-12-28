
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import room_type as room_type_crud
from app.schemas.room_type import (
    RoomTypeCreate,
    RoomTypeUpdate,
    RoomTypeResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/room-types",
    tags=["Room Types"],
)


# Create a new room type (Admin only)
@router.post(
    "/",
    response_model=RoomTypeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_room_type(
    room_type_data: RoomTypeCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    existing_room_type = room_type_crud.get_room_type_by_name(
        db,
        room_type_data.name,
    )

    if existing_room_type:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Room type already exists",
        )

    return room_type_crud.create_room_type(db, room_type_data)


# Get all room types (Admin only)
@router.get("/", response_model=list[RoomTypeResponse])
def get_room_types(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return room_type_crud.get_room_types(db, skip, limit)


# Get room type by name (Admin only)
# Static route must be declared before dynamic ID route
@router.get("/by-name/{name}", response_model=RoomTypeResponse)
def get_room_type_by_name(
    name: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room_type = room_type_crud.get_room_type_by_name(db, name)

    if not room_type:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room type not found",
        )

    return room_type


# Get room type by ID (Admin only)
@router.get("/{room_type_id}", response_model=RoomTypeResponse)
def get_room_type_by_id(
    room_type_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room_type = room_type_crud.get_room_type_by_id(db, room_type_id)

    if not room_type:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room type not found",
        )

    return room_type


# Update room type (Admin only)
@router.put("/{room_type_id}", response_model=RoomTypeResponse)
def update_room_type(
    room_type_id: int,
    room_type_data: RoomTypeUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room_type = room_type_crud.get_room_type_by_id(db, room_type_id)

    if not room_type:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room type not found",
        )

    # Check duplicate name
    if room_type_data.name is not None:
        existing_room_type = room_type_crud.get_room_type_by_name(
            db,
            room_type_data.name,
        )

        if existing_room_type and existing_room_type.id != room_type_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Room type name already exists",
            )

    return room_type_crud.update_room_type(
        db,
        room_type,
        room_type_data,
    )


# Delete room type (Admin only)
@router.delete(
    "/{room_type_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_room_type(
    room_type_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room_type = room_type_crud.get_room_type_by_id(db, room_type_id)

    if not room_type:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room type not found",
        )

    room_type_crud.delete_room_type(db, room_type)

    return None
