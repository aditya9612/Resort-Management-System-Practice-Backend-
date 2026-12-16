from datetime import date
from decimal import Decimal
from uuid import uuid4

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.guest import Guest
from app.models.room import Room
from app.repositories.booking_repository import room_has_overlap


def create_booking(db: Session, data, user_id: int | None = None):
    guest = db.get(Guest, data.guest_id)
    if not guest:
        raise HTTPException(status_code=404, detail="Guest not found")

    room = db.get(Room, data.room_id)
    if not room or not room.is_active:
        raise HTTPException(status_code=404, detail="Active room not found")

    check_in = getattr(data, "check_in_date", None) or getattr(data, "check_in", None)
    check_out = getattr(data, "check_out_date", None) or getattr(data, "check_out", None)

    adults = getattr(data, "adults", None)
    children = getattr(data, "children", 0) or 0
    if adults is not None:
        total_guests = adults + children
    else:
        total_guests = getattr(data, "number_of_guests", 1)
        adults = total_guests

    if total_guests > room.capacity:
        raise HTTPException(
            status_code=400,
            detail="Guest count exceeds room capacity",
        )

    if check_in < date.today():
        raise HTTPException(
            status_code=400,
            detail="check_in_date cannot be in the past",
        )

    if room_has_overlap(db, room.id, check_in, check_out):
        raise HTTPException(
            status_code=409,
            detail="Room is not available for selected dates",
        )

    nights = (check_out - check_in).days
    nightly_rate = getattr(data, "price_per_night", None) or room.price_per_night or Decimal("0.00")
    total = Decimal(str(nightly_rate)) * nights
    booking_number = getattr(data, "booking_number", None) or f"BK-{uuid4().hex[:10].upper()}"

    booking = Booking(
        user_id=user_id,
        booking_number=booking_number,
        guest_id=data.guest_id,
        room_id=data.room_id,
        check_in_date=check_in,
        check_out_date=check_out,
        adults=adults,
        children=children,
        total_nights=nights,
        price_per_night=nightly_rate,
        total_amount=total,
        special_requests=getattr(data, "special_requests", None),
        status=getattr(data, "status", "PENDING") or "PENDING",
        booking_source=getattr(data, "booking_source", None),
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return booking
