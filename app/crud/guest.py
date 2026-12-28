
from sqlalchemy.orm import Session

from app.models.guest import Guest
from app.models.booking import Booking
from app.models.booking_guest import BookingGuest
from app.schemas.guest import GuestCreate, GuestUpdate


def create_guest(db: Session, guest: GuestCreate):
    guest_data = guest.model_dump()

    existing_phone = db.query(Guest).filter(
        Guest.phone == guest_data["phone"]
    ).first()

    if existing_phone:
        raise ValueError("Guest with this phone number already exists.")

    if guest_data.get("email"):
        existing_email = db.query(Guest).filter(
            Guest.email == guest_data["email"]
        ).first()

        if existing_email:
            raise ValueError("Guest with this email already exists.")

    db_guest = Guest(**guest_data)

    try:
        db.add(db_guest)
        db.commit()
        db.refresh(db_guest)
        return db_guest
    except Exception:
        db.rollback()
        raise


def get_guest(db: Session, guest_id: int):
    return db.query(Guest).filter(
        Guest.id == guest_id
    ).first()


def get_all_guests(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Guest).offset(skip).limit(limit).all()


def update_guest(db: Session, guest_id: int, guest: GuestUpdate):
    db_guest = get_guest(db, guest_id)

    if db_guest is None:
        return None

    update_data = guest.model_dump(exclude_unset=True)

    if update_data.get("phone") is not None:
        existing_phone = db.query(Guest).filter(
            Guest.phone == update_data["phone"],
            Guest.id != guest_id
        ).first()

        if existing_phone:
            raise ValueError("Another guest already uses this phone number.")

    if update_data.get("email") is not None:
        existing_email = db.query(Guest).filter(
            Guest.email == update_data["email"],
            Guest.id != guest_id
        ).first()

        if existing_email:
            raise ValueError("Another guest already uses this email.")

    try:
        for key, value in update_data.items():
            setattr(db_guest, key, value)

        db.commit()
        db.refresh(db_guest)
        return db_guest
    except Exception:
        db.rollback()
        raise


def delete_guest(db: Session, guest_id: int):
    db_guest = get_guest(db, guest_id)

    if db_guest is None:
        return None

    existing_booking = db.query(Booking).filter(
        Booking.guest_id == guest_id
    ).first()

    existing_additional_guest = db.query(BookingGuest).filter(
        BookingGuest.guest_id == guest_id
    ).first()

    if existing_booking or existing_additional_guest:
        raise ValueError(
            "Cannot delete guest because booking records exist."
        )

    try:
        db.delete(db_guest)
        db.commit()
        return db_guest
    except Exception:
        db.rollback()
        raise
