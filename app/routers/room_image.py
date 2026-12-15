
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.depends import get_db, get_current_admin
from app.crud import room_image
from app.schemas.room_image import (
    RoomImageCreate,
    RoomImageUpdate,
    RoomImageResponse
)


router = APIRouter(
    prefix="/room-images",
    tags=["Room Images"],
    dependencies=[Depends(get_current_admin)]
)


# Create Room Image
@router.post(
    "/",
    response_model=RoomImageResponse,
    status_code=status.HTTP_201_CREATED
)
def create_room_image_api(
    image_data: RoomImageCreate,
    db: Session = Depends(get_db)
):
    db_image = room_image.create_room_image(db, image_data)

    if db_image is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    return db_image


# Get All Room Images
@router.get("/", response_model=list[RoomImageResponse])
def get_all_room_images_api(
    db: Session = Depends(get_db)
):
    return room_image.get_all_room_images(db)


# Get Room Images By Room Number
@router.get(
    "/room/{room_number}",
    response_model=list[RoomImageResponse]
)
def get_room_images_by_room_number_api(
    room_number: str,
    db: Session = Depends(get_db)
):
    images = room_image.get_room_images_by_room_number(
        db, room_number
    )

    if images is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    return images


# Update Room Image
@router.put("/{image_id}", response_model=RoomImageResponse)
def update_room_image_api(
    image_id: int,
    image_data: RoomImageUpdate,
    db: Session = Depends(get_db)
):
    db_image = room_image.get_room_image_by_id(db, image_id)

    if db_image is None:
        raise HTTPException(
            status_code=404,
            detail="Room Image not found"
        )

    updated_image = room_image.update_room_image(
        db, db_image, image_data
    )

    return updated_image


# Get Room Image By ID
@router.get("/{image_id}", response_model=RoomImageResponse)
def get_room_image_by_id_api(
    image_id: int,
    db: Session = Depends(get_db)
):
    db_image = room_image.get_room_image_by_id(db, image_id)

    if db_image is None:
        raise HTTPException(
            status_code=404,
            detail="Room Image not found"
        )

    return db_image


# Delete Room Image
@router.delete("/{image_id}")
def delete_room_image_api(
    image_id: int,
    db: Session = Depends(get_db)
):
    db_image = room_image.get_room_image_by_id(db, image_id)

    if db_image is None:
        raise HTTPException(
            status_code=404,
            detail="Room Image not found"
        )

    room_image.delete_room_image(db, db_image)

    return {
        "message": "Room Image deleted successfully"
    }
