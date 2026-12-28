
from sqlalchemy.orm import Session

from app.models.booking_status_history import BookingStatusHistory
from app.models.booking import Booking
from app.schemas.booking_history import BookingHistoryCreate


def create_booking_history(
    db: Session,
    history: BookingHistoryCreate
):
    try:
        booking = db.query(Booking).filter(
            Booking.id == history.booking_id
        ).with_for_update().first()

        if booking is None:
            raise ValueError("Booking not found.")

        if history.new_status == history.old_status:
            raise ValueError("New status must be different from old status.")

        if booking.booking_status != history.new_status:
            raise ValueError(
                "Booking status must be updated before creating history."
            )

        db_history = BookingStatusHistory(
            **history.model_dump()
        )

        db.add(db_history)
        db.commit()
        db.refresh(db_history)

        return db_history

    except Exception:
        db.rollback()
        raise


def get_booking_history(db: Session, history_id: int):
    return db.query(BookingStatusHistory).filter(
        BookingStatusHistory.id == history_id
    ).first()


def get_all_booking_history(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(BookingStatusHistory)
        .order_by(BookingStatusHistory.changed_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_history_by_booking(db: Session, booking_id: int):
    return (
        db.query(BookingStatusHistory)
        .filter(BookingStatusHistory.booking_id == booking_id)
        .order_by(BookingStatusHistory.changed_at.desc())
        .all()
    )


def delete_booking_history(db: Session, history_id: int):
    db_history = get_booking_history(db, history_id)

    if db_history is None:
        return None

    raise ValueError(
        "Booking history is an audit record and cannot be deleted."
    )
