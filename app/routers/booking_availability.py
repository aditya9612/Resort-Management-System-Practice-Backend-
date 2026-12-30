from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.booking import AvailabilityRequest, AvailabilityResponse
from app.crud.booking import room_is_available

router=APIRouter(prefix="/bookings",tags=["Booking Availability"])
@router.post("/availability",response_model=AvailabilityResponse)
def check_availability(data:AvailabilityRequest,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    try:
        available,conflicts=room_is_available(db,data.room_id,data.check_in_date,data.check_out_date)
        return AvailabilityResponse(room_id=data.room_id,available=available,conflicting_booking_ids=[x.id for x in conflicts])
    except ValueError as e:raise HTTPException(404,str(e))
