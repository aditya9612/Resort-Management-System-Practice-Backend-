
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud.room_image import (
    create_room_image,
    get_room_images,
    get_room_image,
    delete_room_image,
)

router = APIRouter(prefix="/room-images", tags=["Room Images"])


@router.post("/")
def add_room_image(data: dict, db: Session = Depends(get_db)):
    return create_room_image(db, data)


@router.get("/room/{room_id}")
def list_room_images(
    room_id: int,
    db: Session = Depends(get_db)
):
    return get_room_images(db, room_id)


@router.get("/{image_id}")
def get_room_image_details(
    image_id: int,
    db: Session = Depends(get_db)
):
    image = get_room_image(db, image_id)

    if image is None:
        raise HTTPException(status_code=404, detail="Room image not found")

    return image


@router.delete("/{image_id}")
def remove_room_image(
    image_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_room_image(db, image_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Room image not found")

    return {"message": "Room image deleted successfully"}
