from datetime import datetime
from decimal import Decimal
from sqlalchemy.orm import Session
from app.models.booking import Booking
from app.models.booking_cancellation import BookingCancellation
from app.models.payment import Payment
from app.models.refund import Refund
from app.models.booking_status_history import BookingStatusHistory

def cancel_booking(db: Session, booking: Booking, reason: str, charge: Decimal, user_id: int):
    if booking.booking_status in {"CANCELLED","CHECKED_OUT"}: raise ValueError("Booking cannot be cancelled in its current status")
    if charge < 0 or charge > booking.total_amount: raise ValueError("Cancellation charge must be between zero and booking total")
    if booking.cancellation: raise ValueError("Booking cancellation already exists")
    paid = sum((p.amount for p in booking.payments if p.payment_status in {"COMPLETED", "PARTIALLY_REFUNDED", "REFUNDED"}), Decimal("0.00"))
    prior_refunds = sum((r.amount for r in db.query(Refund).filter(Refund.booking_id==booking.id, Refund.refund_status.in_({"PENDING","COMPLETED"})).all()), Decimal("0.00"))
    refundable = max(Decimal("0.00"), paid-prior_refunds-charge)
    obj=BookingCancellation(booking_id=booking.id,cancellation_reason=reason,cancelled_by=user_id,cancellation_charge=charge,refund_amount=refundable,cancellation_status="APPROVED")
    old=booking.booking_status; booking.booking_status="CANCELLED"
    db.add(obj); db.add(BookingStatusHistory(booking_id=booking.id,old_status=old,new_status="CANCELLED",changed_by=user_id,remarks=reason))
    db.commit(); db.refresh(obj); return obj

def list_cancellations(db):
    return db.query(BookingCancellation).order_by(BookingCancellation.id.desc()).all()
