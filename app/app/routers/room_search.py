
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.depends import get_db, get_current_admin
from app.curd import room_search

from app.schemas.room_search import (
    RoomNumberSearchResponse,
    RoomTypeSearchResponse
)


router = APIRouter(
    prefix="/room-search",
    tags=["Room Search"],
    dependencies=[Depends(get_current_admin)]
)


# Search By Room Number
@router.get(
    "/number/{room_number}",
    response_model=RoomNumberSearchResponse
)
def search_room_by_number_api(
    room_number: str,
    db: Session = Depends(get_db)
):

    room_data = room_search.search_room_by_number(
        db, room_number
    )

    if room_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found"
        )

    return room_data


# Search By Room Type
@router.get(
    "/type/{room_type_name}",
    response_model=RoomTypeSearchResponse
)
def search_rooms_by_type_api(
    room_type_name: str,
    db: Session = Depends(get_db)
):

    room_data = room_search.search_rooms_by_type(
        db, room_type_name
    )

    if room_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room Type not found"
        )

    return room_data
