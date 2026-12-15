<<<<<<< HEAD

from datetime import date
from decimal import Decimal

from fastapi import HTTPException
from sqlalchemy.orm import Session

=======
from datetime import date
from fastapi import HTTPException
from sqlalchemy.orm import Session
>>>>>>> origin/yukta1
from app.models.booking import Booking
from app.models.guest import Guest
from app.models.room import Room
from app.repositories.booking_repository import room_has_overlap

<<<<<<< HEAD

def create_booking(db: Session, data, user_id: int):

    guest = db.get(Guest, data.guest_id)

    if not guest:
        raise HTTPException(status_code=404, detail="Guest not found")

    room = db.get(Room, data.room_id)

    if not room or not room.is_active:
        raise HTTPException(status_code=404, detail="Active room not found")

    total_guests = data.adults + data.children

    if total_guests > room.capacity:
        raise HTTPException(
            status_code=400,
            detail="Guest count exceeds room capacity"
        )

    if data.check_in_date < date.today():
        raise HTTPException(
            status_code=400,
            detail="check_in_date cannot be in the past"
        )

    if room_has_overlap(
        db,
        room.id,
        data.check_in_date,
        data.check_out_date
    ):
        raise HTTPException(
            status_code=409,
            detail="Room is not available for selected dates"
        )

    nights = (data.check_out_date - data.check_in_date).days

    total = Decimal(str(data.price_per_night)) * nights

    booking = Booking(
        user_id=user_id,
        booking_number=data.booking_number,
        guest_id=data.guest_id,
        room_id=data.room_id,
        check_in_date=data.check_in_date,
        check_out_date=data.check_out_date,
        adults=data.adults,
        children=data.children,
        total_nights=nights,
        price_per_night=data.price_per_night,
        total_amount=total,
        special_requests=data.special_requests,
        status=data.status,
        booking_source=data.booking_source
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

=======
def create_booking(db: Session, data):
    guest = db.get(Guest, data.guest_id)
    if not guest:
        raise HTTPException(status_code=404, detail="Guest not found")
    room = db.get(Room, data.room_id)
    if not room or not room.is_active:
        raise HTTPException(status_code=404, detail="Active room not found")
    if data.number_of_guests > room.capacity:
        raise HTTPException(status_code=400, detail="Guest count exceeds room capacity")
    if data.check_in < date.today():
        raise HTTPException(status_code=400, detail="check_in cannot be in the past")
    if room_has_overlap(db, room.id, data.check_in, data.check_out):
        raise HTTPException(status_code=409, detail="Room is not available for selected dates")
    nights = (data.check_out - data.check_in).days
    total = float(room.price_per_night) * nights
    booking = Booking(
        guest_id=data.guest_id, room_id=data.room_id,
        check_in=data.check_in, check_out=data.check_out,
        number_of_guests=data.number_of_guests,
        total_amount=total, status="PENDING_PAYMENT"
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
>>>>>>> origin/yukta1
    return booking
