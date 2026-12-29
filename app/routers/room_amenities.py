
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import room_amenity as room_amenity_crud
from app.crud import room as room_crud
from app.crud import amenity as amenity_crud
from app.schemas.room_amenity import (
    RoomAmenityCreate,
    RoomAmenityResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/room-amenities",
    tags=["Room Amenities"],
)


# Assign an amenity to a room (Admin only)
@router.post(
    "/",
    response_model=RoomAmenityResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_room_amenity(
    room_amenity_data: RoomAmenityCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    # Check whether room exists
    room = room_crud.get_room_by_id(
        db,
        room_amenity_data.room_id,
    )

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )

    # Check whether amenity exists
    amenity = amenity_crud.get_amenity_by_id(
        db,
        room_amenity_data.amenity_id,
    )

    if not amenity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Amenity not found",
        )

    # Check duplicate assignment
    existing_assignments = room_amenity_crud.get_amenities_by_room(
        db,
        room_amenity_data.room_id,
    )

    for assignment in existing_assignments:
        if assignment.amenity_id == room_amenity_data.amenity_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="This amenity is already assigned to this room",
            )

    return room_amenity_crud.create_room_amenity(
        db,
        room_amenity_data,
    )


# Get all room-amenity relationships (Admin only)
@router.get("/", response_model=list[RoomAmenityResponse])
def get_room_amenities(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return room_amenity_crud.get_room_amenities(
        db,
        skip,
        limit,
    )


# Get all amenities assigned to a room (Admin only)
# Static routes must be declared before dynamic ID route
@router.get("/by-room/{room_id}", response_model=list[RoomAmenityResponse])
def get_amenities_by_room(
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

    return room_amenity_crud.get_amenities_by_room(db, room_id)


# Get all rooms assigned to an amenity (Admin only)
@router.get(
    "/by-amenity/{amenity_id}",
    response_model=list[RoomAmenityResponse],
)
def get_rooms_by_amenity(
    amenity_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    amenity = amenity_crud.get_amenity_by_id(db, amenity_id)

    if not amenity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Amenity not found",
        )

    return room_amenity_crud.get_rooms_by_amenity(db, amenity_id)


# Get room-amenity relationship by ID (Admin only)
@router.get("/{room_amenity_id}", response_model=RoomAmenityResponse)
def get_room_amenity_by_id(
    room_amenity_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room_amenity = room_amenity_crud.get_room_amenity_by_id(
        db,
        room_amenity_id,
    )

    if not room_amenity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room amenity assignment not found",
        )

    return room_amenity


# Remove an amenity assignment from a room (Admin only)
@router.delete(
    "/{room_amenity_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_room_amenity(
    room_amenity_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room_amenity = room_amenity_crud.get_room_amenity_by_id(
        db,
        room_amenity_id,
    )

    if not room_amenity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room amenity assignment not found",
        )

    room_amenity_crud.delete_room_amenity(db, room_amenity)

    return None
