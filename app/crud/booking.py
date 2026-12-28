
from uuid import uuid4
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.guest import Guest
from app.models.room import Room
from app.models.payment import Payment
from app.models.booking_cancellation import BookingCancellation
from app.models.booking_status_history import BookingStatusHistory
from app.models.booking_guest import BookingGuest
from app.models.booking_discount import BookingDiscount

from app.schemas.booking import BookingCreate, BookingUpdate


BLOCKING_STATUSES = [
    "PENDING",
    "CONFIRMED",
    "CHECKED_IN",
    "CHECKED_OUT",
]


def check_room_availability(
    db: Session,
    room_id: int,
    check_in_date,
    check_out_date,
    exclude_booking_id: int | None = None,
):
    query = db.query(Booking).filter(
        Booking.room_id == room_id,
        Booking.booking_status.in_(BLOCKING_STATUSES),
        Booking.check_in_date < check_out_date,
        Booking.check_out_date > check_in_date,
    )

    if exclude_booking_id is not None:
        query = query.filter(Booking.id != exclude_booking_id)

    return query.first() is None


def create_booking(
    db: Session,
    booking: BookingCreate,
    created_by: int
):
    if booking.check_out_date <= booking.check_in_date:
        raise ValueError("Check-out date must be after check-in date.")

    try:
        guest = db.query(Guest).filter(
            Guest.id == booking.guest_id
        ).first()

        if guest is None:
            raise ValueError("Guest not found.")

        # Lock room row to reduce simultaneous double bookings.
        room = db.query(Room).filter(
            Room.id == booking.room_id
        ).with_for_update().first()

        if room is None:
            raise ValueError("Room not found.")

        if not check_room_availability(
            db,
            booking.room_id,
            booking.check_in_date,
            booking.check_out_date,
        ):
            raise ValueError("Room is not available for the selected dates.")

        number_of_nights = (
            booking.check_out_date - booking.check_in_date
        ).days

        price_per_night = Decimal(str(booking.price_per_night))
        subtotal = price_per_night * number_of_nights

        # Discounts are applied separately through BookingDiscount.
        discount_amount = Decimal("0.00")
        tax_amount = Decimal(str(booking.tax_amount))

        total_amount = subtotal - discount_amount + tax_amount

        if total_amount < 0:
            raise ValueError("Total amount cannot be negative.")

        db_booking = Booking(
            booking_number=f"BK-{uuid4().hex[:12].upper()}",
            guest_id=booking.guest_id,
            room_id=booking.room_id,
            check_in_date=booking.check_in_date,
            check_out_date=booking.check_out_date,
            adults=booking.adults,
            children=booking.children,
            number_of_nights=number_of_nights,
            price_per_night=price_per_night,
            subtotal=subtotal,
            discount_amount=discount_amount,
            tax_amount=tax_amount,
            total_amount=total_amount,
            special_requests=booking.special_requests,
            created_by=created_by,
        )

        db.add(db_booking)
        db.commit()
        db.refresh(db_booking)

        return db_booking

    except Exception:
        db.rollback()
        raise


def get_booking(db: Session, booking_id: int):
    return db.query(Booking).filter(
        Booking.id == booking_id
    ).first()


def get_all_bookings(
    db: Session,
    skip: int = 0,
    limit: int = 100
):
    return (
        db.query(Booking)
        .order_by(Booking.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_booking(
    db: Session,
    booking_id: int,
    booking_data: BookingUpdate
):
    try:
        db_booking = db.query(Booking).filter(
            Booking.id == booking_id
        ).with_for_update().first()

        if db_booking is None:
            return None

        update_data = booking_data.model_dump(exclude_unset=True)

        new_room_id = update_data.get("room_id", db_booking.room_id)
        new_check_in = update_data.get(
            "check_in_date", db_booking.check_in_date
        )
        new_check_out = update_data.get(
            "check_out_date", db_booking.check_out_date
        )

        if new_check_in is None or new_check_out is None:
            raise ValueError("Booking dates are required.")

        if new_check_out <= new_check_in:
            raise ValueError("Check-out date must be after check-in date.")

        if "room_id" in update_data:
            room = db.query(Room).filter(
                Room.id == new_room_id
            ).with_for_update().first()

            if room is None:
                raise ValueError("Room not found.")

        dates_or_room_changed = (
            new_room_id != db_booking.room_id
            or new_check_in != db_booking.check_in_date
            or new_check_out != db_booking.check_out_date
        )

        if dates_or_room_changed:
            if db_booking.booking_status in ["CANCELLED", "CHECKED_OUT"]:
                raise ValueError(
                    "Cannot change room or dates for this booking status."
                )

            if not check_room_availability(
                db,
                new_room_id,
                new_check_in,
                new_check_out,
                exclude_booking_id=booking_id,
            ):
                raise ValueError(
                    "Room is not available for the selected dates."
                )

        for field, value in update_data.items():
            setattr(db_booking, field, value)

        if dates_or_room_changed:
            db_booking.number_of_nights = (
                new_check_out - new_check_in
            ).days

            db_booking.subtotal = (
                Decimal(str(db_booking.price_per_night))
                * db_booking.number_of_nights
            )

            if Decimal(str(db_booking.discount_amount)) > db_booking.subtotal:
                raise ValueError(
                    "Discount cannot exceed the updated subtotal."
                )

            db_booking.total_amount = (
                db_booking.subtotal
                - Decimal(str(db_booking.discount_amount))
                + Decimal(str(db_booking.tax_amount))
            )

        db.commit()
        db.refresh(db_booking)

        return db_booking

    except Exception:
        db.rollback()
        raise


def delete_booking(db: Session, booking_id: int):
    try:
        db_booking = db.query(Booking).filter(
            Booking.id == booking_id
        ).with_for_update().first()

        if db_booking is None:
            return None

        related_records = [
            db.query(Payment).filter(
                Payment.booking_id == booking_id
            ).first(),

            db.query(BookingCancellation).filter(
                BookingCancellation.booking_id == booking_id
            ).first(),

            db.query(BookingStatusHistory).filter(
                BookingStatusHistory.booking_id == booking_id
            ).first(),

            db.query(BookingGuest).filter(
                BookingGuest.booking_id == booking_id
            ).first(),

            db.query(BookingDiscount).filter(
                BookingDiscount.booking_id == booking_id
            ).first(),
        ]

        if any(record is not None for record in related_records):
            raise ValueError(
                "Cannot delete booking because related records exist."
            )

        db.delete(db_booking)
        db.commit()

        return db_booking

    except Exception:
        db.rollback()
        raise
