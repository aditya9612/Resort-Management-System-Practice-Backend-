from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.booking_cancellation import BookingCancellationCreate,BookingCancellationResponse
from app.crud.booking import get_booking
from app.crud.booking_cancellation import cancel_booking,list_cancellations
router=APIRouter(prefix="/bookings",tags=["Booking Cancellations"])
@router.post("/{booking_id}/cancel",response_model=BookingCancellationResponse,status_code=status.HTTP_201_CREATED)
def cancel(booking_id:int,data:BookingCancellationCreate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    booking=get_booking(db,booking_id)
    if not booking:raise HTTPException(404,"Booking not found")
    try:return cancel_booking(db,booking,data.cancellation_reason,data.cancellation_charge,user.id)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
@router.get("/cancellations",response_model=list[BookingCancellationResponse])
def all_cancellations(db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    return list_cancellations(db)
