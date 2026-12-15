
from decimal import Decimal

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.models.booking import Booking
from app.models.guest import Guest
from app.models.room import Room

from app.schemas.booking import BookingCreate, BookingUpdate


# AUTOMATIC BOOKING CALCULATION
def calculate_booking_amount(
    check_in_date,
    check_out_date,
    price_per_night
):

    total_nights = (
        check_out_date - check_in_date
    ).days

    if total_nights <= 0:
        raise HTTPException(
            status_code=400,
            detail="Check-out date must be after check-in date"
        )

    total_amount = (
        Decimal(total_nights) * Decimal(price_per_night)
    )

    return total_nights, total_amount


# CHECK ROOM BOOKING OVERLAP
def check_room_availability(
    db: Session,
    room_id: int,
    check_in_date,
    check_out_date,
    exclude_booking_id: int = None
):

    query = db.query(Booking).filter(
        Booking.room_id == room_id,
        Booking.status != "CANCELLED",
        Booking.check_in_date < check_out_date,
        Booking.check_out_date > check_in_date
    )

    if exclude_booking_id is not None:
        query = query.filter(
            Booking.id != exclude_booking_id
        )

    existing_booking = query.first()

    if existing_booking:
        raise HTTPException(
            status_code=409,
            detail="Room is already booked for these dates"
        )


# CREATE BOOKING
def create_booking(db: Session, booking: BookingCreate):

    if booking.check_out_date <= booking.check_in_date:
        raise HTTPException(
            status_code=400,
            detail="Check-out date must be after check-in date"
        )

    existing_booking = db.query(Booking).filter(
        Booking.booking_number == booking.booking_number
    ).first()

    if existing_booking:
        raise HTTPException(
            status_code=409,
            detail="Booking number already exists"
        )

    guest = db.query(Guest).filter(
        Guest.id == booking.guest_id
    ).first()

    if guest is None:
        raise HTTPException(
            status_code=404,
            detail="Guest not found"
        )

    room = db.query(Room).filter(
        Room.id == booking.room_id
    ).first()

    if room is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    if room.status != "AVAILABLE":
        raise HTTPException(
            status_code=409,
            detail="Room is not available for booking"
        )

    check_room_availability(
        db,
        booking.room_id,
        booking.check_in_date,
        booking.check_out_date
    )

    # Calculate nights and amount automatically
    total_nights, total_amount = calculate_booking_amount(
        booking.check_in_date,
        booking.check_out_date,
        booking.price_per_night
    )

    booking_data = booking.model_dump()

    booking_data["total_nights"] = total_nights
    booking_data["total_amount"] = total_amount

    db_booking = Booking(**booking_data)

    try:
        db.add(db_booking)
        db.commit()
        db.refresh(db_booking)

        return db_booking

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Booking could not be created due to a duplicate or invalid reference"
        )


# GET ALL BOOKINGS
def get_bookings(db: Session, skip: int = 0, limit: int = 100):

    return (
        db.query(Booking)
        .offset(skip)
        .limit(limit)
        .all()
    )


# GET BOOKING BY ID
def get_booking(db: Session, booking_id: int):

    return (
        db.query(Booking)
        .filter(Booking.id == booking_id)
        .first()
    )


# UPDATE BOOKING
def update_booking(
    db: Session,
    booking_id: int,
    booking_data: BookingUpdate
):

    db_booking = get_booking(db, booking_id)

    if db_booking is None:
        return None

    update_data = booking_data.model_dump(
        exclude_unset=True
    )

    check_in = update_data.get(
        "check_in_date",
        db_booking.check_in_date
    )

    check_out = update_data.get(
        "check_out_date",
        db_booking.check_out_date
    )

    price = update_data.get(
        "price_per_night",
        db_booking.price_per_night
    )

    if check_out <= check_in:
        raise HTTPException(
            status_code=400,
            detail="Check-out date must be after check-in date"
        )

    if "guest_id" in update_data:
        guest = db.query(Guest).filter(
            Guest.id == update_data["guest_id"]
        ).first()

        if guest is None:
            raise HTTPException(
                status_code=404,
                detail="Guest not found"
            )

    if "room_id" in update_data:
        room = db.query(Room).filter(
            Room.id == update_data["room_id"]
        ).first()

        if room is None:
            raise HTTPException(
                status_code=404,
                detail="Room not found"
            )

        if room.status != "AVAILABLE":
            raise HTTPException(
                status_code=409,
                detail="Room is not available for booking"
            )

    target_room_id = update_data.get(
        "room_id",
        db_booking.room_id
    )

    target_status = update_data.get(
        "status",
        db_booking.status
    )

    if target_status != "CANCELLED":
        check_room_availability(
            db,
            target_room_id,
            check_in,
            check_out,
            exclude_booking_id=booking_id
        )

    if "booking_number" in update_data:
        existing_booking = db.query(Booking).filter(
            Booking.booking_number == update_data["booking_number"],
            Booking.id != booking_id
        ).first()

        if existing_booking:
            raise HTTPException(
                status_code=409,
                detail="Booking number already exists"
            )

    # Automatically recalculate nights and amount
    total_nights, total_amount = calculate_booking_amount(
        check_in,
        check_out,
        price
    )

    update_data["total_nights"] = total_nights
    update_data["total_amount"] = total_amount

    for key, value in update_data.items():
        setattr(db_booking, key, value)

    try:
        db.commit()
        db.refresh(db_booking)

        return db_booking

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Booking update failed due to a duplicate or invalid reference"
        )


# DELETE BOOKING
def delete_booking(db: Session, booking_id: int):

    db_booking = get_booking(db, booking_id)

    if db_booking is None:
        return None

    db.delete(db_booking)
    db.commit()

    return db_booking
