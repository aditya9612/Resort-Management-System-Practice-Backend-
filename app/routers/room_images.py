
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import room_image as room_image_crud
from app.crud import room as room_crud
from app.schemas.room_image import (
    RoomImageCreate,
    RoomImageUpdate,
    RoomImageResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/room-images",
    tags=["Room Images"],
)


# Add a new image to a room (Admin only)
@router.post(
    "/",
    response_model=RoomImageResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_room_image(
    image_data: RoomImageCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    room = room_crud.get_room_by_id(db, image_data.room_id)

    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )

    return room_image_crud.create_room_image(db, image_data)


# Get all room images (Admin only)
@router.get("/", response_model=list[RoomImageResponse])
def get_all_room_images(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return room_image_crud.get_all_room_images(db, skip, limit)


# Get all images of a particular room (Admin only)
@router.get("/by-room/{room_id}", response_model=list[RoomImageResponse])
def get_room_images(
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

    return room_image_crud.get_room_images(db, room_id)


# Get image by ID (Admin only)
@router.get("/{image_id}", response_model=RoomImageResponse)
def get_room_image_by_id(
    image_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    image = room_image_crud.get_room_image_by_id(db, image_id)

    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room image not found",
        )

    return image


# Update room image information (Admin only)
@router.put("/{image_id}", response_model=RoomImageResponse)
def update_room_image(
    image_id: int,
    image_data: RoomImageUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    image = room_image_crud.get_room_image_by_id(db, image_id)

    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room image not found",
        )

    return room_image_crud.update_room_image(
        db,
        image,
        image_data,
    )


# Delete room image (Admin only)
@router.delete(
    "/{image_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_room_image(
    image_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    image = room_image_crud.get_room_image_by_id(db, image_id)

    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room image not found",
        )

    room_image_crud.delete_room_image(db, image)

    return None
