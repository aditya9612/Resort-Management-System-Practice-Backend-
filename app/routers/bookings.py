<<<<<<< HEAD

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.auth import get_current_user
from app.models.booking import Booking
from app.schemas.booking import BookingCreate, BookingResponse
from app.services.booking_service import create_booking


router = APIRouter(
    prefix="/api/v1/bookings",
    tags=["Bookings"]
)


@router.post("", response_model=BookingResponse, status_code=201)
def add_booking(
    payload: BookingCreate,
    user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return create_booking(db, payload, int(user_id))


@router.get("", response_model=list[BookingResponse])
def list_bookings(
    user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return db.scalars(
        select(Booking)
        .where(Booking.user_id == int(user_id))
        .order_by(Booking.id.desc())
    ).all()


@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(
    booking_id: int,
    user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    booking = db.scalar(
        select(Booking).where(
            Booking.id == booking_id,
            Booking.user_id == int(user_id)
        )
    )

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    return booking


@router.patch("/{booking_id}/cancel", response_model=BookingResponse)
def cancel_booking(
    booking_id: int,
    user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    booking = db.scalar(
        select(Booking).where(
            Booking.id == booking_id,
            Booking.user_id == int(user_id)
        )
    )

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    if booking.status == "CANCELLED":
        raise HTTPException(status_code=409, detail="Booking already cancelled")

    if booking.status in ["CHECKED_IN", "CHECKED_OUT"]:
        raise HTTPException(
            status_code=400,
            detail="Checked-in or checked-out booking cannot be cancelled"
        )

    booking.status = "CANCELLED"

    db.commit()
    db.refresh(booking)

=======
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.booking import Booking
from app.schemas.booking import BookingCreate, BookingOut
from app.services.booking_service import create_booking

router = APIRouter(prefix="/api/v1/bookings", tags=["Bookings"])

@router.post("", response_model=BookingOut, status_code=201)
def add_booking(payload: BookingCreate, db: Session = Depends(get_db)):
    return create_booking(db, payload)

@router.get("", response_model=list[BookingOut])
def list_bookings(db: Session = Depends(get_db)):
    return db.scalars(select(Booking).order_by(Booking.id.desc())).all()

@router.get("/{booking_id}", response_model=BookingOut)
def get_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.get(Booking, booking_id)
    if not booking: raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.patch("/{booking_id}/cancel", response_model=BookingOut)
def cancel_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.get(Booking, booking_id)
    if not booking: raise HTTPException(status_code=404, detail="Booking not found")
    if booking.status == "CANCELLED":
        raise HTTPException(status_code=409, detail="Booking already cancelled")
    if booking.status == "COMPLETED":
        raise HTTPException(status_code=400, detail="Completed booking cannot be cancelled")
    booking.status = "CANCELLED"
    db.commit(); db.refresh(booking)
>>>>>>> origin/yukta1
    return booking
