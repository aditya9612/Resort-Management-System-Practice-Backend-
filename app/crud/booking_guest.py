from sqlalchemy.orm import Session

from app.models.booking_guest import BookingGuest
from app.models.booking import Booking
from app.models.guest import Guest
from app.schemas.booking_guest import BookingGuestCreate


def create_booking_guest(db: Session, booking_guest: BookingGuestCreate):
    booking = db.query(Booking).filter(
        Booking.id == booking_guest.booking_id
    ).first()

    if booking is None:
        raise ValueError("Booking not found.")

    guest = db.query(Guest).filter(
        Guest.id == booking_guest.guest_id
    ).first()

    if guest is None:
        raise ValueError("Guest not found.")

    existing = db.query(BookingGuest).filter(
        BookingGuest.booking_id == booking_guest.booking_id,
        BookingGuest.guest_id == booking_guest.guest_id
    ).first()

    if existing:
        raise ValueError("This guest is already added to this booking.")

    db_booking_guest = BookingGuest(**booking_guest.model_dump())

    try:
        db.add(db_booking_guest)
        db.commit()
        db.refresh(db_booking_guest)
        return db_booking_guest
    except Exception:
        db.rollback()
        raise


def get_booking_guest(db: Session, booking_guest_id: int):
    return db.query(BookingGuest).filter(
        BookingGuest.id == booking_guest_id
    ).first()


def get_all_booking_guests(db: Session, skip: int = 0, limit: int = 100):
    return db.query(BookingGuest).offset(skip).limit(limit).all()


def get_guests_by_booking(db: Session, booking_id: int):
    return db.query(BookingGuest).filter(
        BookingGuest.booking_id == booking_id
    ).all()


def delete_booking_guest(db: Session, booking_guest_id: int):
    db_booking_guest = get_booking_guest(db, booking_guest_id)

    if db_booking_guest is None:
        return None

    try:
        db.delete(db_booking_guest)
        db.commit()
        return db_booking_guest
    except Exception:
        db.rollback()
        raise
