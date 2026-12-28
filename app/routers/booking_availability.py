
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.booking_availability import (
    BookingAvailabilityRequest,
    RoomAvailabilityResponse,
)
from app.crud import booking_availability as availability_crud


router = APIRouter(
    prefix="/availability",
    tags=["Booking Availability"]
)


@router.post(
    "/",
    response_model=list[RoomAvailabilityResponse]
)
def check_available_rooms(
    request: BookingAvailabilityRequest,
    db: Session = Depends(get_db)
):
    return availability_crud.check_room_availability(
        db,
        request.check_in_date,
        request.check_out_date
    )


@router.post(
    "/room/{room_id}",
    response_model=RoomAvailabilityResponse
)
def check_specific_room(
    room_id: int,
    request: BookingAvailabilityRequest,
    db: Session = Depends(get_db)
):
    result = availability_crud.check_specific_room_availability(
        db,
        room_id,
        request.check_in_date,
        request.check_out_date
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found."
        )

    return result