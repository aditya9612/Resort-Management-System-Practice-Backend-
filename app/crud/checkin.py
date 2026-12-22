
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.checkin import CheckIn
from app.models.booking import Booking
from app.models.room import Room
from app.schemas.checkin import CheckInCreate


def create_checkin(db: Session, data: CheckInCreate):

    booking = db.query(Booking).filter(
        Booking.id == data.booking_id
    ).first()

    if booking is None:
        raise HTTPException(404, "Booking not found")

    if booking.status != "CONFIRMED":
        raise HTTPException(
            409,
            "Only confirmed bookings can check in"
        )

    existing = db.query(CheckIn).filter(
        CheckIn.booking_id == data.booking_id
    ).first()

    if existing:
        raise HTTPException(409, "Booking already checked in")

    room = db.query(Room).filter(
        Room.id == booking.room_id
    ).first()

    if room is None or room.status != "AVAILABLE":
        raise HTTPException(409, "Room is not available")

    checkin = CheckIn(
        booking_id=booking.id,
        guest_id=booking.guest_id,
        room_id=booking.room_id,
        id_proof_type=data.id_proof_type,
        id_proof_number=data.id_proof_number,
        number_of_guests=data.number_of_guests,
        notes=data.notes,
        checked_in_by=data.checked_in_by
    )

    try:
        booking.status = "CHECKED_IN"
        room.status = "OCCUPIED"

        db.add(checkin)
        db.commit()
        db.refresh(checkin)

        return checkin

    except Exception:
        db.rollback()
        raise


def get_checkins(db: Session, skip: int = 0, limit: int = 100):

    return db.query(CheckIn).offset(skip).limit(limit).all()


def get_checkin(db: Session, checkin_id: int):

    return db.query(CheckIn).filter(
        CheckIn.id == checkin_id
    ).first()
