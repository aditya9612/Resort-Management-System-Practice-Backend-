
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.refund import (
    RefundCreate,
    RefundUpdate,
    RefundResponse
)
from app.crud import refund as refund_crud


router = APIRouter(
    prefix="/refunds",
    tags=["Refunds"]
)


@router.post("/", response_model=RefundResponse, status_code=status.HTTP_201_CREATED)
def create_refund(refund: RefundCreate, db: Session = Depends(get_db)):
    return refund_crud.create_refund(db, refund)


@router.get("/", response_model=list[RefundResponse])
def get_all_refunds(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return refund_crud.get_all_refunds(db, skip, limit)


@router.get("/payment/{payment_id}", response_model=list[RefundResponse])
def get_refunds_by_payment(
    payment_id: int,
    db: Session = Depends(get_db)
):
    return refund_crud.get_refunds_by_payment(db, payment_id)


@router.get("/{refund_id}", response_model=RefundResponse)
def get_refund(refund_id: int, db: Session = Depends(get_db)):
    refund = refund_crud.get_refund(db, refund_id)

    if refund is None:
        raise HTTPException(status_code=404, detail="Refund not found")

    return refund


@router.put("/{refund_id}", response_model=RefundResponse)
def update_refund(
    refund_id: int,
    refund: RefundUpdate,
    db: Session = Depends(get_db)
):
    updated_refund = refund_crud.update_refund(
        db, refund_id, refund
    )

    if updated_refund is None:
        raise HTTPException(status_code=404, detail="Refund not found")

    return updated_refund


@router.delete("/{refund_id}")
def delete_refund(refund_id: int, db: Session = Depends(get_db)):
    deleted_refund = refund_crud.delete_refund(db, refund_id)

    if deleted_refund is None:
        raise HTTPException(status_code=404, detail="Refund not found")

    return {"message": "Refund deleted successfully"}
