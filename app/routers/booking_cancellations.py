
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.booking_cancellation import (
    BookingCancellationCreate,
    BookingCancellationResponse
)
from app.crud import booking_cancellation as cancellation_crud


router = APIRouter(
    prefix="/booking-cancellations",
    tags=["Booking Cancellations"]
)


@router.post(
    "/",
    response_model=BookingCancellationResponse,
    status_code=status.HTTP_201_CREATED
)
def create_cancellation(
    cancellation: BookingCancellationCreate,
    db: Session = Depends(get_db)
):
    existing = cancellation_crud.get_cancellation_by_booking(
        db, cancellation.booking_id
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Booking is already cancelled"
        )

    return cancellation_crud.create_booking_cancellation(
        db, cancellation
    )


@router.get(
    "/",
    response_model=list[BookingCancellationResponse]
)
def get_all_cancellations(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return cancellation_crud.get_all_booking_cancellations(
        db, skip, limit
    )


@router.get(
    "/{cancellation_id}",
    response_model=BookingCancellationResponse
)
def get_cancellation(
    cancellation_id: int,
    db: Session = Depends(get_db)
):
    cancellation = cancellation_crud.get_booking_cancellation(
        db, cancellation_id
    )

    if cancellation is None:
        raise HTTPException(
            status_code=404,
            detail="Cancellation not found"
        )

    return cancellation


@router.patch(
    "/{cancellation_id}/refund-status",
    response_model=BookingCancellationResponse
)
def update_cancellation_refund_status(
    cancellation_id: int,
    refund_status: Literal[
        "PENDING",
        "PROCESSING",
        "REFUNDED",
        "NOT_APPLICABLE",
        "FAILED"
    ],
    db: Session = Depends(get_db)
):
    updated = cancellation_crud.update_refund_status(
        db, cancellation_id, refund_status
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Cancellation not found"
        )

    return updated
