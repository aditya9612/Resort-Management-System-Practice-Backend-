from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.booking import Booking
from app.models.payment import Payment
from app.schemas.payment import PaymentCreate, PaymentOut

router = APIRouter(prefix="/api/v1/payments", tags=["Payments - Demo Only"])

@router.post("", response_model=PaymentOut, status_code=201)
def create_demo_payment(payload: PaymentCreate, db: Session = Depends(get_db)):
    """Creates a DEMO payment record only. It does not charge a card or contact a gateway."""
    booking = db.get(Booking, payload.booking_id)
    if not booking: raise HTTPException(status_code=404, detail="Booking not found")
    if booking.status == "CANCELLED": raise HTTPException(status_code=400, detail="Cancelled booking cannot be paid")
    payment = Payment(
        booking_id=booking.id, amount=booking.total_amount,
        method=payload.method, status="PENDING",
        transaction_reference=payload.transaction_reference
    )
    db.add(payment); db.commit(); db.refresh(payment)
    return payment

@router.get("", response_model=list[PaymentOut])
def list_payments(db: Session = Depends(get_db)):
    return db.scalars(select(Payment).order_by(Payment.id.desc())).all()

@router.get("/{payment_id}", response_model=PaymentOut)
def get_payment(payment_id: int, db: Session = Depends(get_db)):
    payment = db.get(Payment, payment_id)
    if not payment: raise HTTPException(status_code=404, detail="Payment not found")
    return payment
