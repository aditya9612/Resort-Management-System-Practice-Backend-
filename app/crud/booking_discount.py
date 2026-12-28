
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

from sqlalchemy.orm import Session

from app.models.booking_discount import BookingDiscount
from app.models.booking import Booking
from app.models.discount import Discount
from app.schemas.booking_discount import BookingDiscountCreate


def create_booking_discount(
    db: Session,
    booking_discount: BookingDiscountCreate,
):
    data = booking_discount.model_dump()

    booking = db.query(Booking).filter(
        Booking.id == data["booking_id"]
    ).with_for_update().first()

    if booking is None:
        raise ValueError("Booking not found.")

    discount = db.query(Discount).filter(
        Discount.id == data["discount_id"]
    ).with_for_update().first()

    if discount is None:
        raise ValueError("Discount not found.")

    if not discount.is_active:
        raise ValueError("This discount is inactive.")

    today = date.today()

    if today < discount.start_date or today > discount.end_date:
        raise ValueError("Discount is not valid today.")

    if booking.subtotal < discount.min_booking_amount:
        raise ValueError("Booking does not meet the minimum amount.")

    existing = db.query(BookingDiscount).filter(
        BookingDiscount.booking_id == booking.id,
        BookingDiscount.discount_id == discount.id,
    ).first()

    if existing:
        raise ValueError("This discount is already applied to the booking.")

    if discount.usage_limit is not None:
        usage_count = db.query(BookingDiscount).filter(
            BookingDiscount.discount_id == discount.id
        ).count()

        if usage_count >= discount.usage_limit:
            raise ValueError("Discount usage limit has been reached.")

    subtotal = Decimal(str(booking.subtotal))

    if discount.discount_type == "PERCENTAGE":
        amount = (
            subtotal * Decimal(str(discount.discount_value))
            / Decimal("100")
        )
    elif discount.discount_type == "FIXED":
        amount = Decimal(str(discount.discount_value))
    else:
        raise ValueError("Invalid discount type.")

    if discount.max_discount_amount is not None:
        amount = min(
            amount,
            Decimal(str(discount.max_discount_amount)),
        )

    previous_discount = Decimal(str(booking.discount_amount or 0))
    amount = min(amount, subtotal - previous_discount)

    if amount <= 0:
        raise ValueError("No additional discount can be applied.")

    amount = amount.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )

    db_booking_discount = BookingDiscount(
        booking_id=booking.id,
        discount_id=discount.id,
        discount_amount=amount,
    )

    try:
        db.add(db_booking_discount)

        booking.discount_amount = previous_discount + amount

        booking.total_amount = (
            subtotal
            - booking.discount_amount
            + Decimal(str(booking.tax_amount or 0))
        )

        db.commit()
        db.refresh(db_booking_discount)

        return db_booking_discount

    except Exception:
        db.rollback()
        raise


def get_booking_discount(db: Session, booking_discount_id: int):
    return db.query(BookingDiscount).filter(
        BookingDiscount.id == booking_discount_id
    ).first()


def get_all_booking_discounts(
    db: Session,
    skip: int = 0,
    limit: int = 100,
):
    return db.query(BookingDiscount).offset(skip).limit(limit).all()


def get_discounts_by_booking(db: Session, booking_id: int):
    return db.query(BookingDiscount).filter(
        BookingDiscount.booking_id == booking_id
    ).all()


def delete_booking_discount(db: Session, booking_discount_id: int):
    db_booking_discount = get_booking_discount(
        db, booking_discount_id
    )

    if db_booking_discount is None:
        return None

    booking = db.query(Booking).filter(
        Booking.id == db_booking_discount.booking_id
    ).with_for_update().first()

    if booking is None:
        raise ValueError("Related booking not found.")

    try:
        booking.discount_amount = max(
            Decimal("0.00"),
            Decimal(str(booking.discount_amount))
            - Decimal(str(db_booking_discount.discount_amount)),
        )

        booking.total_amount = (
            Decimal(str(booking.subtotal))
            - booking.discount_amount
            + Decimal(str(booking.tax_amount or 0))
        )

        db.delete(db_booking_discount)
        db.commit()

        return db_booking_discount

    except Exception:
        db.rollback()
        raise
