
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.payment import (
    PaymentCreate,
    PaymentUpdate,
    PaymentResponse
)
from app.crud import payment as payment_crud


router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.post("/", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    return payment_crud.create_payment(db, payment)


@router.get("/", response_model=list[PaymentResponse])
def get_all_payments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return payment_crud.get_all_payments(db, skip, limit)


@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment(payment_id: int, db: Session = Depends(get_db)):
    payment = payment_crud.get_payment(db, payment_id)

    if payment is None:
        raise HTTPException(status_code=404, detail="Payment not found")

    return payment


@router.get("/booking/{booking_id}", response_model=list[PaymentResponse])
def get_payments_by_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    return payment_crud.get_payments_by_booking(db, booking_id)


@router.put("/{payment_id}", response_model=PaymentResponse)
def update_payment(
    payment_id: int,
    payment: PaymentUpdate,
    db: Session = Depends(get_db)
):
    updated_payment = payment_crud.update_payment(
        db, payment_id, payment
    )

    if updated_payment is None:
        raise HTTPException(status_code=404, detail="Payment not found")

    return updated_payment


@router.delete("/{payment_id}")
def delete_payment(payment_id: int, db: Session = Depends(get_db)):
    deleted_payment = payment_crud.delete_payment(db, payment_id)

    if deleted_payment is None:
        raise HTTPException(status_code=404, detail="Payment not found")

    return {"message": "Payment deleted successfully"}
