
from decimal import Decimal
from sqlalchemy.orm import Session

from app.models.booking_cancellation import BookingCancellation
from app.models.booking import Booking
from app.schemas.booking_cancellation import BookingCancellationCreate


def create_booking_cancellation(
    db: Session,
    cancellation: BookingCancellationCreate
):
    try:
        booking = db.query(Booking).filter(
            Booking.id == cancellation.booking_id
        ).with_for_update().first()

        if booking is None:
            raise ValueError("Booking not found.")

        if booking.booking_status == "CANCELLED":
            raise ValueError("Booking is already cancelled.")

        if booking.booking_status in ["CHECKED_IN", "CHECKED_OUT"]:
            raise ValueError(
                "Cannot cancel a booking that is checked in or checked out."
            )

        existing = db.query(BookingCancellation).filter(
            BookingCancellation.booking_id == cancellation.booking_id
        ).first()

        if existing:
            raise ValueError(
                "Cancellation request already exists for this booking."
            )

        db_cancellation = BookingCancellation(
            booking_id=cancellation.booking_id,
            cancellation_reason=cancellation.cancellation_reason,
            cancelled_by=cancellation.cancelled_by,
            cancellation_charge=Decimal("0.00"),
            refund_amount=Decimal("0.00"),
            cancellation_status="REQUESTED",
        )

        booking.booking_status = "CANCELLED"

        db.add(db_cancellation)
        db.commit()
        db.refresh(db_cancellation)

        return db_cancellation

    except Exception:
        db.rollback()
        raise


def get_booking_cancellation(db: Session, cancellation_id: int):
    return db.query(BookingCancellation).filter(
        BookingCancellation.id == cancellation_id
    ).first()


def get_all_booking_cancellations(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(BookingCancellation)
        .order_by(BookingCancellation.cancellation_date.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_cancellation_by_booking(db: Session, booking_id: int):
    return db.query(BookingCancellation).filter(
        BookingCancellation.booking_id == booking_id
    ).first()


def update_cancellation_status(
    db: Session,
    cancellation_id: int,
    cancellation_status: str
):
    allowed_statuses = [
        "REQUESTED",
        "APPROVED",
        "REJECTED",
        "COMPLETED",
    ]

    if cancellation_status not in allowed_statuses:
        raise ValueError("Invalid cancellation status.")

    try:
        cancellation = db.query(BookingCancellation).filter(
            BookingCancellation.id == cancellation_id
        ).with_for_update().first()

        if cancellation is None:
            return None

        cancellation.cancellation_status = cancellation_status

        db.commit()
        db.refresh(cancellation)

        return cancellation

    except Exception:
        db.rollback()
        raise
