<<<<<<< HEAD

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.booking import Booking


def room_has_overlap(
    db: Session,
    room_id: int,
    check_in,
    check_out
) -> bool:

    stmt = select(Booking).where(
        Booking.room_id == room_id,
        Booking.status.in_([
            "PENDING",
            "CONFIRMED",
            "CHECKED_IN"
        ]),
        Booking.check_in_date < check_out,
        Booking.check_out_date > check_in
    )

=======
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.booking import Booking

def room_has_overlap(db: Session, room_id: int, check_in, check_out) -> bool:
    stmt = select(Booking).where(
        Booking.room_id == room_id,
        Booking.status.in_(["PENDING_PAYMENT", "CONFIRMED"]),
        Booking.check_in < check_out,
        Booking.check_out > check_in,
    )
>>>>>>> origin/yukta1
    return db.scalar(stmt) is not None
