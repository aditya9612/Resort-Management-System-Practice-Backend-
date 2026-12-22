
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.booking import (
    BookingCreate,
    BookingUpdate,
    BookingResponse
)

from app.crud.booking import (
    create_booking,
    get_bookings,
    get_booking,
    update_booking,
    delete_booking
)


# Create Booking Router
router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


# CREATE BOOKING
@router.post(
    "/",
    response_model=BookingResponse,
    status_code=201
)
def create_booking_api(
    booking: BookingCreate,
    db: Session = Depends(get_db)
):

    return create_booking(db, booking)


# GET ALL BOOKINGS
@router.get(
    "/",
    response_model=list[BookingResponse]
)
def get_bookings_api(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):

    return get_bookings(
        db,
        skip=skip,
        limit=limit
    )


# GET BOOKING BY ID
@router.get(
    "/{booking_id}",
    response_model=BookingResponse
)
def get_booking_api(
    booking_id: int,
    db: Session = Depends(get_db)
):

    db_booking = get_booking(db, booking_id)

    if db_booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return db_booking


# UPDATE BOOKING
@router.put(
    "/{booking_id}",
    response_model=BookingResponse
)
def update_booking_api(
    booking_id: int,
    booking_data: BookingUpdate,
    db: Session = Depends(get_db)
):

    db_booking = update_booking(
        db,
        booking_id,
        booking_data
    )

    if db_booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return db_booking


# DELETE BOOKING
@router.delete(
    "/{booking_id}"
)
def delete_booking_api(
    booking_id: int,
    db: Session = Depends(get_db)
):

    db_booking = delete_booking(
        db,
        booking_id
    )

    if db_booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return {
        "message": "Booking deleted successfully",
        "booking_id": booking_id
    }
