
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.booking_guest import (
    BookingGuestCreate,
    BookingGuestResponse
)
from app.crud import booking_guest as booking_guest_crud


router = APIRouter(
    prefix="/booking-guests",
    tags=["Booking Guests"]
)


@router.post(
    "/",
    response_model=BookingGuestResponse,
    status_code=status.HTTP_201_CREATED
)
def create_booking_guest(
    booking_guest: BookingGuestCreate,
    db: Session = Depends(get_db)
):
    try:
        return booking_guest_crud.create_booking_guest(db, booking_guest)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )


@router.get("/", response_model=list[BookingGuestResponse])
def get_all_booking_guests(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    if skip < 0:
        raise HTTPException(status_code=400, detail="Skip cannot be negative.")

    if limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail="Limit must be between 1 and 100.")

    return booking_guest_crud.get_all_booking_guests(db, skip, limit)


@router.get(
    "/booking/{booking_id}",
    response_model=list[BookingGuestResponse]
)
def get_guests_by_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    return booking_guest_crud.get_guests_by_booking(db, booking_id)


@router.get("/{booking_guest_id}", response_model=BookingGuestResponse)
def get_booking_guest(
    booking_guest_id: int,
    db: Session = Depends(get_db)
):
    booking_guest = booking_guest_crud.get_booking_guest(db, booking_guest_id)

    if booking_guest is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking guest not found"
        )

    return booking_guest


@router.delete("/{booking_guest_id}")
def delete_booking_guest(
    booking_guest_id: int,
    db: Session = Depends(get_db)
):
    deleted = booking_guest_crud.delete_booking_guest(db, booking_guest_id)

    if deleted is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking guest not found"
        )

    return {"message": "Booking guest deleted successfully"}