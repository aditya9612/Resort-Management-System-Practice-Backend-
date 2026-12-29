from datetime import datetime
from decimal import Decimal
from uuid import uuid4
from app.models.refund import Refund
from app.models.payment import Payment
from app.models.booking import Booking

def create_refund(db, data, user_id):
    payment=db.query(Payment).filter(Payment.id==data.payment_id).with_for_update().first()
    booking=db.query(Booking).filter(Booking.id==data.booking_id).first()
    if not payment or not booking: raise ValueError("Payment or booking not found")
    if payment.booking_id != booking.id: raise ValueError("Payment does not belong to the supplied booking")
    if payment.payment_status not in {"COMPLETED","PARTIALLY_REFUNDED"}: raise ValueError("Only completed payments can be refunded")
    prior=db.query(Refund).filter(Refund.payment_id==payment.id,Refund.refund_status.in_({"PENDING","COMPLETED"})).all()
    reserved=sum((r.amount for r in prior),Decimal("0.00"))
    if data.amount > payment.amount-reserved: raise ValueError("Refund exceeds eligible paid amount")
    processed_at=datetime.utcnow() if data.refund_status=="COMPLETED" else None
    obj=Refund(refund_number=f"RF-{datetime.utcnow():%Y%m%d}-{uuid4().hex[:8].upper()}",processed_by=user_id,processed_at=processed_at,**data.model_dump())
    db.add(obj); db.flush()
    if data.refund_status=="COMPLETED":
        completed=sum((r.amount for r in prior if r.refund_status=="COMPLETED"),Decimal("0.00"))+data.amount
        payment.payment_status="REFUNDED" if completed >= payment.amount else "PARTIALLY_REFUNDED"
    db.commit(); db.refresh(obj); return obj

def list_refunds(db, booking_id=None):
    q=db.query(Refund)
    if booking_id is not None: q=q.filter(Refund.booking_id==booking_id)
    return q.order_by(Refund.id.desc()).all()


def update_refund_status(db, refund, new_status):
    new_status = new_status.upper()
    if new_status not in {"PENDING", "COMPLETED", "FAILED"}:
        raise ValueError("Invalid refund status")
    if refund.refund_status != "PENDING":
        raise ValueError("Only pending refunds can change status")
    payment = db.query(Payment).filter(Payment.id == refund.payment_id).with_for_update().first()
    if new_status == "COMPLETED":
        completed = db.query(Refund).filter(
            Refund.payment_id == payment.id,
            Refund.id != refund.id,
            Refund.refund_status == "COMPLETED",
        ).all()
        total = sum((r.amount for r in completed), Decimal("0.00")) + refund.amount
        if total > payment.amount:
            raise ValueError("Refund exceeds eligible payment amount")
        refund.processed_at = datetime.utcnow()
        payment.payment_status = "REFUNDED" if total >= payment.amount else "PARTIALLY_REFUNDED"
    else:
        refund.processed_at = None
    refund.refund_status = new_status
    db.commit()
    db.refresh(refund)
    return refund
