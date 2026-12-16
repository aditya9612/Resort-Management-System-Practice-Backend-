
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud.room_type import (
    create_room_type,
    get_all_room_types,
    get_room_type,
    update_room_type,
    delete_room_type,
)

router = APIRouter(prefix="/room-types", tags=["Room Types"])


@router.post("/")
def add_room_type(data: dict, db: Session = Depends(get_db)):
    return create_room_type(db, data)


@router.get("/")
def list_room_types(db: Session = Depends(get_db)):
    return get_all_room_types(db)


@router.get("/{room_type_id}")
def get_room_type_details(
    room_type_id: int,
    db: Session = Depends(get_db)
):
    room_type = get_room_type(db, room_type_id)

    if room_type is None:
        raise HTTPException(status_code=404, detail="Room type not found")

    return room_type


@router.put("/{room_type_id}")
def edit_room_type(
    room_type_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    room_type = update_room_type(db, room_type_id, data)

    if room_type is None:
        raise HTTPException(status_code=404, detail="Room type not found")

    return room_type


@router.delete("/{room_type_id}")
def remove_room_type(
    room_type_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_room_type(db, room_type_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Room type not found")

    return {"message": "Room type deleted successfully"}
