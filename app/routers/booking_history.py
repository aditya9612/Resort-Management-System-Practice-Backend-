from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.booking_history import BookingHistoryResponse
from app.crud.booking_history import list_booking_history
router=APIRouter(prefix="/bookings",tags=["Booking History"])
@router.get("/{booking_id}/history",response_model=list[BookingHistoryResponse])
def history(booking_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    return list_booking_history(db,booking_id)
