
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.booking_history import (
    BookingHistoryCreate,
    BookingHistoryResponse,
)
from app.crud import booking_history as crud


router = APIRouter(
    prefix="/booking-history",
    tags=["Booking History"]
)


@router.post("/", response_model=BookingHistoryResponse)
def create_history(
    history: BookingHistoryCreate,
    db: Session = Depends(get_db)
):
    return crud.create_booking_history(db, history)


@router.get("/", response_model=list[BookingHistoryResponse])
def get_all_history(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return crud.get_all_booking_history(db, skip, limit)


@router.get("/booking/{booking_id}", response_model=list[BookingHistoryResponse])
def get_history_by_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_history_by_booking(db, booking_id)


@router.get("/{history_id}", response_model=BookingHistoryResponse)
def get_history(
    history_id: int,
    db: Session = Depends(get_db)
):
    history = crud.get_booking_history(db, history_id)

    if history is None:
        raise HTTPException(status_code=404, detail="Booking history not found")

    return history
