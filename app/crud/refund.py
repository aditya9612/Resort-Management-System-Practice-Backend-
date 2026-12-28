
from datetime import datetime
from decimal import Decimal
from uuid import uuid4

from sqlalchemy.orm import Session

from app.models.refund import Refund
from app.models.payment import Payment
from app.schemas.refund import RefundCreate, RefundUpdate


def generate_refund_number():
    return f"REF-{uuid4().hex[:12].upper()}"


def get_refund(db: Session, refund_id: int):
    return db.query(Refund).filter(
        Refund.id == refund_id
    ).first()


def get_all_refunds(db: Session, skip: int = 0, limit: int = 100):
    return (
        db.query(Refund)
        .order_by(Refund.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_refunds_by_payment(db: Session, payment_id: int):
    return db.query(Refund).filter(
        Refund.payment_id == payment_id
    ).order_by(Refund.created_at.desc()).all()


def create_refund(db: Session, refund: RefundCreate):
    try:
        payment = (
            db.query(Payment)
            .filter(Payment.id == refund.payment_id)
            .with_for_update()
            .first()
        )

        if payment is None:
            raise ValueError("Payment not found.")

        if payment.booking_id != refund.booking_id:
            raise ValueError(
                "Payment does not belong to the given booking."
            )

        if payment.payment_status not in [
            "COMPLETED",
            "PARTIALLY_REFUNDED",
        ]:
            raise ValueError(
                "Refund can only be created for completed payments."
            )

        existing_refunds = db.query(Refund).filter(
            Refund.payment_id == payment.id,
            Refund.refund_status.in_(["PENDING", "COMPLETED"])
        ).all()

        already_refunded = sum(
            (item.amount for item in existing_refunds),
            Decimal("0.00")
        )

        remaining_amount = payment.amount - already_refunded

        if refund.amount > remaining_amount:
            raise ValueError(
                f"Refund exceeds remaining refundable amount: {remaining_amount}."
            )

        db_refund = Refund(
            payment_id=refund.payment_id,
            booking_id=refund.booking_id,
            amount=refund.amount,
            refund_reason=refund.refund_reason,
            processed_by=refund.processed_by,
            refund_method=refund.refund_method,
            refund_number=generate_refund_number(),
            refund_status="PENDING",
        )

        db.add(db_refund)
        db.commit()
        db.refresh(db_refund)

        return db_refund

    except Exception:
        db.rollback()
        raise


def update_refund(
    db: Session,
    refund_id: int,
    refund: RefundUpdate
):
    try:
        db_refund = (
            db.query(Refund)
            .filter(Refund.id == refund_id)
            .with_for_update()
            .first()
        )

        if db_refund is None:
            return None

        if db_refund.refund_status != "PENDING":
            raise ValueError(
                "Only pending refunds can be updated."
            )

        update_data = refund.model_dump(exclude_unset=True)

        new_status = update_data.get("refund_status")

        if new_status not in [None, "COMPLETED", "FAILED"]:
            raise ValueError("Invalid refund status.")

        if new_status == "COMPLETED":
            payment = (
                db.query(Payment)
                .filter(Payment.id == db_refund.payment_id)
                .with_for_update()
                .first()
            )

            if payment is None:
                raise ValueError("Related payment not found.")

            db_refund.processed_at = datetime.utcnow()

            completed_refunds = db.query(Refund).filter(
                Refund.payment_id == payment.id,
                Refund.refund_status == "COMPLETED"
            ).all()

            total_refunded = sum(
                (item.amount for item in completed_refunds),
                Decimal("0.00")
            ) + db_refund.amount

            if total_refunded > payment.amount:
                raise ValueError(
                    "Total refunds cannot exceed payment amount."
                )

            if total_refunded == payment.amount:
                payment.payment_status = "REFUNDED"
            else:
                payment.payment_status = "PARTIALLY_REFUNDED"

        for key, value in update_data.items():
            if key == "processed_at" and new_status == "COMPLETED":
                continue
            setattr(db_refund, key, value)

        db.commit()
        db.refresh(db_refund)

        return db_refund

    except Exception:
        db.rollback()
        raise


def delete_refund(db: Session, refund_id: int):
    try:
        db_refund = (
            db.query(Refund)
            .filter(Refund.id == refund_id)
            .with_for_update()
            .first()
        )

        if db_refund is None:
            return None

        if db_refund.refund_status != "PENDING":
            raise ValueError(
                "Only pending refunds can be deleted."
            )

        db.delete(db_refund)
        db.commit()

        return db_refund

    except Exception:
        db.rollback()
        raise
