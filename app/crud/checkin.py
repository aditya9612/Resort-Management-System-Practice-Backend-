
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.checkin import Checkin
from app.models.booking import Booking
from app.models.booking_status_history import BookingStatusHistory
from app.models.guest import Guest
from app.models.room import Room
from app.schemas.checkin import CheckinCreate, CheckinUpdate


def generate_checkin_number(db: Session) -> str:
    last_checkin = (
        db.query(Checkin)
        .order_by(Checkin.id.desc())
        .first()
    )
    next_id = last_checkin.id + 1 if last_checkin else 1
    return f"CHK-{datetime.now().year}-{next_id:05d}"


def create_checkin(
    db: Session,
    checkin_data: CheckinCreate,
    checked_in_by: int
):
    try:
        data = checkin_data.model_dump()

        booking = (
            db.query(Booking)
            .filter(Booking.id == data["booking_id"])
            .with_for_update()
            .first()
        )

        if not booking:
            raise ValueError("Booking not found")

        if booking.booking_status not in {"PENDING", "CONFIRMED"}:
            raise ValueError(
                "Booking must be PENDING or CONFIRMED for check-in"
            )

        guest = (
            db.query(Guest)
            .filter(Guest.id == data["guest_id"])
            .first()
        )

        if not guest:
            raise ValueError("Guest not found")

        room = (
            db.query(Room)
            .filter(Room.id == data["room_id"])
            .with_for_update()
            .first()
        )

        if not room:
            raise ValueError("Room not found")

        if booking.guest_id != data["guest_id"]:
            raise ValueError("Guest does not belong to this booking")

        if booking.room_id != data["room_id"]:
            raise ValueError("Room does not belong to this booking")

        if not data["id_proof_verified"]:
            raise ValueError("ID proof must be verified before check-in")

        if (
            data["number_of_guests"]
            > booking.adults + booking.children
        ):
            raise ValueError("Guest count exceeds booking guest count")

        if str(room.status).lower() != "available":
            raise ValueError("Room is not available for check-in")

        existing_checkin = (
            db.query(Checkin)
            .filter(Checkin.booking_id == booking.id)
            .first()
        )

        if existing_checkin:
            raise ValueError("Check-in already exists for this booking")

        checkin = Checkin(
            **data,
            checked_in_by=checked_in_by,
            checkin_number=generate_checkin_number(db)
        )

        old_status = booking.booking_status

        db.add(checkin)
        db.flush()

        booking.booking_status = "CHECKED_IN"
        room.status = "occupied"

        db.add(
            BookingStatusHistory(
                booking_id=booking.id,
                old_status=old_status,
                new_status="CHECKED_IN",
                changed_by=checked_in_by,
                remarks="Booking checked in"
            )
        )

        db.commit()
        db.refresh(checkin)

        return checkin

    except Exception:
        db.rollback()
        raise


def get_all_checkins(db: Session):
    return (
        db.query(Checkin)
        .order_by(Checkin.id.desc())
        .all()
    )


def get_checkin_by_id(db: Session, checkin_id: int):
    return (
        db.query(Checkin)
        .filter(Checkin.id == checkin_id)
        .first()
    )


def update_checkin(
    db: Session,
    checkin_id: int,
    checkin_data: CheckinUpdate
):
    checkin = get_checkin_by_id(db, checkin_id)

    if not checkin:
        return None

    try:
        update_data = checkin_data.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(checkin, field, value)

        db.commit()
        db.refresh(checkin)

        return checkin

    except Exception:
        db.rollback()
        raise


def delete_checkin(db: Session, checkin_id: int):
    checkin = get_checkin_by_id(db, checkin_id)

    if not checkin:
        return None

    try:
        db.delete(checkin)
        db.commit()
        return checkin

    except Exception:
        db.rollback()
        raise
