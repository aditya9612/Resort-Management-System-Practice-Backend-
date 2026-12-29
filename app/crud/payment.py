from datetime import datetime
from decimal import Decimal
from uuid import uuid4
from app.models.payment import Payment
from app.models.booking import Booking
from app.models.refund import Refund

def paid_amount(db, booking_id):
    payments=db.query(Payment).filter(Payment.booking_id==booking_id, Payment.payment_status.in_({"COMPLETED", "PARTIALLY_REFUNDED", "REFUNDED"})).all()
    return sum((p.amount for p in payments), Decimal("0.00"))

def refunded_amount(db, booking_id):
    refunds=db.query(Refund).filter(Refund.booking_id==booking_id, Refund.refund_status=="COMPLETED").all()
    return sum((r.amount for r in refunds), Decimal("0.00"))

def outstanding_balance(db, booking):
    return max(Decimal("0.00"), booking.total_amount-paid_amount(db, booking.id)+refunded_amount(db, booking.id))

def create_payment(db, data, user_id):
    booking=db.query(Booking).filter(Booking.id==data.booking_id).with_for_update().first()
    if not booking: raise ValueError("Booking not found")
    pending = db.query(Payment).filter(Payment.booking_id==booking.id, Payment.payment_status=="PENDING").all()
    reserved = sum((p.amount for p in pending), Decimal("0.00"))
    if data.payment_status != "FAILED" and data.amount > max(Decimal("0.00"), outstanding_balance(db, booking)-reserved):
        raise ValueError("Payment amount exceeds the available outstanding booking balance")
    obj=Payment(payment_number=f"PAY-{datetime.utcnow():%Y%m%d}-{uuid4().hex[:8].upper()}",received_by=user_id,payment_date=datetime.utcnow() if data.payment_status=="COMPLETED" else None,**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj); return obj

def list_payments(db, booking_id=None):
    q=db.query(Payment)
    if booking_id is not None: q=q.filter(Payment.booking_id==booking_id)
    return q.order_by(Payment.id.desc()).all()

def get_payment(db, payment_id): return db.query(Payment).filter(Payment.id==payment_id).first()


def update_payment_status(db, payment, new_status):
    new_status = new_status.upper()
    if new_status not in {"PENDING", "COMPLETED", "FAILED"}:
        raise ValueError("Invalid payment status")
    if payment.payment_status != "PENDING":
        raise ValueError("Only pending payments can change status")
    if new_status == "COMPLETED":
        booking = db.query(Booking).filter(Booking.id == payment.booking_id).with_for_update().first()
        other_pending = db.query(Payment).filter(
            Payment.booking_id == booking.id,
            Payment.id != payment.id,
            Payment.payment_status == "PENDING",
        ).all()
        reserved = sum((p.amount for p in other_pending), Decimal("0.00"))
        if payment.amount > max(Decimal("0.00"), outstanding_balance(db, booking)-reserved):
            raise ValueError("Completing this payment would exceed the outstanding balance")
        payment.payment_date = datetime.utcnow()
    else:
        payment.payment_date = None
    payment.payment_status = new_status
    db.commit()
    db.refresh(payment)
    return payment
