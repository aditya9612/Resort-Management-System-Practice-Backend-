
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db

from app.schemas.room import (
    RoomCreate,
    RoomUpdate,
    RoomResponse
)

from app.crud import room as room_crud


router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)


# CREATE ROOM
@router.post(
    "/",
    response_model=RoomResponse,
    status_code=status.HTTP_201_CREATED
)
def create_room(
    room: RoomCreate,
    db: Session = Depends(get_db)
):

    return room_crud.create_room(db, room)


# GET ALL ROOMS
@router.get(
    "/",
    response_model=List[RoomResponse]
)
def get_rooms(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):

    return room_crud.get_rooms(db, skip, limit)


# GET ROOM BY ID
@router.get(
    "/{room_id}",
    response_model=RoomResponse
)
def get_room(
    room_id: int,
    db: Session = Depends(get_db)
):

    db_room = room_crud.get_room(db, room_id)

    if db_room is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    return db_room


# UPDATE ROOM
@router.put(
    "/{room_id}",
    response_model=RoomResponse
)
def update_room(
    room_id: int,
    room: RoomUpdate,
    db: Session = Depends(get_db)
):

    db_room = room_crud.update_room(
        db,
        room_id,
        room
    )

    if db_room is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    return db_room


# DELETE ROOM
@router.delete(
    "/{room_id}",
    status_code=status.HTTP_200_OK
)
def delete_room(
    room_id: int,
    db: Session = Depends(get_db)
):

    db_room = room_crud.delete_room(db, room_id)

    if db_room is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    return {
        "message": "Room deleted successfully",
        "room_id": room_id
    }
