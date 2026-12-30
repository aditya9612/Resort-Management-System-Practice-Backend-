
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.checkout import Checkout
from app.models.checkin import Checkin
from app.models.booking import Booking
from app.models.booking_status_history import BookingStatusHistory
from app.models.room import Room
from app.schemas.checkout import CheckoutCreate, CheckoutUpdate


def generate_checkout_number(db: Session) -> str:
    last_checkout = (
        db.query(Checkout)
        .order_by(Checkout.id.desc())
        .first()
    )

    next_id = last_checkout.id + 1 if last_checkout else 1

    return f"CHKOUT-{datetime.now().year}-{next_id:05d}"


def create_checkout(
    db: Session,
    checkout_data: CheckoutCreate,
    checked_out_by: int
):
    try:
        data = checkout_data.model_dump()

        booking = (
            db.query(Booking)
            .filter(Booking.id == data["booking_id"])
            .with_for_update()
            .first()
        )

        if not booking:
            raise ValueError("Booking not found")

        if booking.booking_status != "CHECKED_IN":
            raise ValueError(
                "Booking must be CHECKED_IN before checkout"
            )

        checkin = (
            db.query(Checkin)
            .filter(Checkin.id == data["checkin_id"])
            .first()
        )

        if not checkin:
            raise ValueError("Check-in not found")

        if checkin.booking_id != booking.id:
            raise ValueError(
                "Check-in does not belong to this booking"
            )

        if (
            data["actual_checkout_datetime"]
            < checkin.actual_checkin_datetime
        ):
            raise ValueError(
                "Checkout datetime cannot be before check-in datetime"
            )

        existing_checkout = (
            db.query(Checkout)
            .filter(
                Checkout.booking_id == booking.id
            )
            .first()
        )

        if existing_checkout:
            raise ValueError(
                "Checkout already exists for this booking"
            )

        room = (
            db.query(Room)
            .filter(Room.id == checkin.room_id)
            .with_for_update()
            .first()
        )

        if not room:
            raise ValueError("Room not found")

        total_charges = (
            data["extra_charges"] + data["damage_charges"]
        )

        checkout = Checkout(
            **data,
            checked_out_by=checked_out_by,
            checkout_number=generate_checkout_number(db),
            total_additional_charges=total_charges
        )

        old_status = booking.booking_status

        db.add(checkout)
        db.flush()

        booking.booking_status = "CHECKED_OUT"

        db.add(
            BookingStatusHistory(
                booking_id=booking.id,
                old_status=old_status,
                new_status="CHECKED_OUT",
                changed_by=checked_out_by,
                remarks="Booking checked out"
            )
        )

        other_active_stays = (
            db.query(Booking)
            .filter(
                Booking.room_id == room.id,
                Booking.booking_status == "CHECKED_IN",
                Booking.id != booking.id
            )
            .first()
        )

        if not other_active_stays:
            room.status = "available"

        db.commit()
        db.refresh(checkout)

        return checkout

    except Exception:
        db.rollback()
        raise


def get_all_checkouts(db: Session):
    return (
        db.query(Checkout)
        .order_by(Checkout.id.desc())
        .all()
    )


def get_checkout_by_id(db: Session, checkout_id: int):
    return (
        db.query(Checkout)
        .filter(Checkout.id == checkout_id)
        .first()
    )


def update_checkout(
    db: Session,
    checkout_id: int,
    checkout_data: CheckoutUpdate
):
    checkout = get_checkout_by_id(db, checkout_id)

    if not checkout:
        return None

    try:
        update_data = checkout_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(checkout, field, value)

        checkout.total_additional_charges = (
            checkout.extra_charges + checkout.damage_charges
        )

        db.commit()
        db.refresh(checkout)

        return checkout

    except Exception:
        db.rollback()
        raise


def delete_checkout(db: Session, checkout_id: int):
    checkout = get_checkout_by_id(db, checkout_id)

    if not checkout:
        return None

    try:
        db.delete(checkout)
        db.commit()

        return checkout

    except Exception:
        db.rollback()
        raise
