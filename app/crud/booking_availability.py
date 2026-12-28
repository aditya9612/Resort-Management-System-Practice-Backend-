
from datetime import date
from sqlalchemy.orm import Session

from app.models.room import Room
from app.models.booking import Booking


BLOCKING_STATUSES = [
    "PENDING",
    "CONFIRMED",
    "CHECKED_IN",
    "CHECKED_OUT",
]


def validate_dates(check_in_date: date, check_out_date: date):
    if check_out_date <= check_in_date:
        raise ValueError("Check-out date must be after check-in date.")


def check_room_availability(
    db: Session,
    check_in_date: date,
    check_out_date: date,
):
    validate_dates(check_in_date, check_out_date)

    rooms = db.query(Room).all()
    availability_results = []

    for room in rooms:
        room_status = (room.status or "").strip().lower()

        existing_booking = db.query(Booking).filter(
            Booking.room_id == room.id,
            Booking.booking_status.in_(BLOCKING_STATUSES),
            Booking.check_in_date < check_out_date,
            Booking.check_out_date > check_in_date,
        ).first()

        is_available = (
            room_status == "available"
            and existing_booking is None
        )

        if room_status != "available":
            message = "Room is not currently available."
        elif existing_booking:
            message = "Room is already booked for selected dates."
        else:
            message = "Room is available for selected dates."

        availability_results.append({
            "room_id": room.id,
            "room_number": room.room_number,
            "status": room.status,
            "is_available": is_available,
            "message": message,
        })

    return availability_results


def check_specific_room_availability(
    db: Session,
    room_id: int,
    check_in_date: date,
    check_out_date: date,
):
    validate_dates(check_in_date, check_out_date)

    room = db.query(Room).filter(
        Room.id == room_id
    ).first()

    if room is None:
        return None

    room_status = (room.status or "").strip().lower()

    existing_booking = db.query(Booking).filter(
        Booking.room_id == room_id,
        Booking.booking_status.in_(BLOCKING_STATUSES),
        Booking.check_in_date < check_out_date,
        Booking.check_out_date > check_in_date,
    ).first()

    is_available = (
        room_status == "available"
        and existing_booking is None
    )

    if room_status != "available":
        message = "Room is not currently available."
    elif existing_booking:
        message = "Room is already booked for selected dates."
    else:
        message = "Room is available for selected dates."

    return {
        "room_id": room.id,
        "room_number": room.room_number,
        "status": room.status,
        "is_available": is_available,
        "message": message,
    }
