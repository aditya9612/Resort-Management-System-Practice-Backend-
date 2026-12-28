
from decimal import Decimal
from uuid import uuid4

from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.models.booking import Booking
from app.models.refund import Refund
from app.schemas.payment import PaymentCreate, PaymentUpdate


def generate_payment_number():
    return f"PAY-{uuid4().hex[:12].upper()}"


def get_payment_balance(db: Session, booking: Booking):
    completed_payments = (
        db.query(Payment)
        .filter(
            Payment.booking_id == booking.id,
            Payment.payment_status.in_(
                ["COMPLETED", "PARTIALLY_REFUNDED"]
            )
        )
        .all()
    )

    total_paid = sum(
        (payment.amount for payment in completed_payments),
        Decimal("0.00")
    )

    completed_refunds = (
        db.query(Refund)
        .filter(
            Refund.booking_id == booking.id,
            Refund.refund_status == "COMPLETED"
        )
        .all()
    )

    total_refunded = sum(
        (refund.amount for refund in completed_refunds),
        Decimal("0.00")
    )

    return booking.total_amount - total_paid + total_refunded


def create_payment(db: Session, payment: PaymentCreate):
    try:
        booking = (
            db.query(Booking)
            .filter(Booking.id == payment.booking_id)
            .with_for_update()
            .first()
        )

        if booking is None:
            raise ValueError("Booking not found.")

        if booking.booking_status == "CANCELLED":
            raise ValueError("Cannot accept payment for cancelled booking.")

        payment_status = payment.payment_status

        if payment_status == "COMPLETED":
            balance = get_payment_balance(db, booking)

            if payment.amount > balance:
                raise ValueError(
                    f"Payment exceeds outstanding balance of {balance}."
                )

        payment_data = payment.model_dump()

        payment_data.pop("payment_status", None)

        db_payment = Payment(
            **payment_data,
            payment_number=generate_payment_number(),
            payment_status=payment_status,
        )

        db.add(db_payment)
        db.commit()
        db.refresh(db_payment)

        return db_payment

    except Exception:
        db.rollback()
        raise


def get_payment(db: Session, payment_id: int):
    return db.query(Payment).filter(
        Payment.id == payment_id
    ).first()


def get_all_payments(db: Session, skip: int = 0, limit: int = 100):
    return (
        db.query(Payment)
        .order_by(Payment.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_payments_by_booking(db: Session, booking_id: int):
    return (
        db.query(Payment)
        .filter(Payment.booking_id == booking_id)
        .order_by(Payment.created_at.desc())
        .all()
    )


def update_payment(
    db: Session,
    payment_id: int,
    payment: PaymentUpdate
):
    try:
        db_payment = (
            db.query(Payment)
            .filter(Payment.id == payment_id)
            .with_for_update()
            .first()
        )

        if db_payment is None:
            return None

        if db_payment.payment_status in [
            "COMPLETED",
            "REFUNDED",
            "PARTIALLY_REFUNDED",
        ]:
            raise ValueError(
                "Completed or refunded payments cannot be edited."
            )

        update_data = payment.model_dump(exclude_unset=True)

        if "payment_status" in update_data:
            new_status = update_data["payment_status"]

            if new_status in ["COMPLETED", "PARTIALLY_REFUNDED", "REFUNDED"]:
                raise ValueError(
                    "Use the payment completion or refund workflow instead."
                )

        for key, value in update_data.items():
            setattr(db_payment, key, value)

        db.commit()
        db.refresh(db_payment)

        return db_payment

    except Exception:
        db.rollback()
        raise


def delete_payment(db: Session, payment_id: int):
    try:
        db_payment = (
            db.query(Payment)
            .filter(Payment.id == payment_id)
            .with_for_update()
            .first()
        )

        if db_payment is None:
            return None

        if db_payment.payment_status != "PENDING":
            raise ValueError(
                "Only pending payments can be deleted."
            )

        existing_refund = db.query(Refund).filter(
            Refund.payment_id == payment_id
        ).first()

        if existing_refund:
            raise ValueError(
                "Cannot delete payment because refund records exist."
            )

        db.delete(db_payment)
        db.commit()

        return db_payment

    except Exception:
        db.rollback()
        raise
