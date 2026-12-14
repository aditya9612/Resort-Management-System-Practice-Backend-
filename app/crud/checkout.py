
from decimal import Decimal

from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.checkout import CheckOut
from app.models.booking import Booking
from app.models.room import Room
from app.schemas.checkout import CheckOutCreate


def create_checkout(db: Session, data: CheckOutCreate):

    booking = db.query(Booking).filter(
        Booking.id == data.booking_id
    ).first()

    if booking is None:
        raise HTTPException(404, "Booking not found")

    if booking.status != "CHECKED_IN":
        raise HTTPException(409, "Booking is not checked in")

    existing = db.query(CheckOut).filter(
        CheckOut.booking_id == data.booking_id
    ).first()

    if existing:
        raise HTTPException(409, "Booking already checked out")

    room = db.query(Room).filter(
        Room.id == booking.room_id
    ).first()

    if room is None:
        raise HTTPException(404, "Room not found")

    room_charges = (
        Decimal(str(booking.total_amount))
    )

    subtotal = (
        room_charges
        + data.food_charges
        + data.service_charges
        + data.extra_charges
    )

    if data.discount > subtotal:
        raise HTTPException(
            400,
            "Discount cannot exceed subtotal"
        )

    final_amount = (
        subtotal - data.discount + data.tax_amount
    )

    checkout = CheckOut(
        booking_id=booking.id,
        guest_id=booking.guest_id,
        room_id=booking.room_id,
        room_charges=room_charges,
        food_charges=data.food_charges,
        service_charges=data.service_charges,
        extra_charges=data.extra_charges,
        discount=data.discount,
        tax_amount=data.tax_amount,
        final_amount=final_amount,
        payment_status=data.payment_status,
        notes=data.notes,
        checked_out_by=data.checked_out_by
    )

    try:
        booking.status = "CHECKED_OUT"
        room.status = "DIRTY"

        db.add(checkout)
        db.commit()
        db.refresh(checkout)

        return checkout

    except Exception:
        db.rollback()
        raise


def get_checkouts(db: Session, skip: int = 0, limit: int = 100):

    return db.query(CheckOut).offset(skip).limit(limit).all()


def get_checkout(db: Session, checkout_id: int):

    return db.query(CheckOut).filter(
        CheckOut.id == checkout_id
    ).first()
