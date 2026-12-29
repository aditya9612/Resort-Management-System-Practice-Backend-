from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.booking import BookingCreate, BookingUpdate, BookingStatusUpdate, BookingResponse
from app.crud.booking import create_booking,list_bookings,get_booking,update_booking,change_status

router=APIRouter(prefix="/bookings",tags=["Bookings"])
@router.post("/",response_model=BookingResponse,status_code=status.HTTP_201_CREATED)
def create(data:BookingCreate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    try:return create_booking(db,data,user.id)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
    except Exception:db.rollback();raise
@router.get("/",response_model=list[BookingResponse])
def list_all(skip:int=Query(0,ge=0),limit:int=Query(100,ge=1,le=500),db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    return list_bookings(db,skip,limit)
@router.get("/{booking_id}",response_model=BookingResponse)
def get_one(booking_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_booking(db,booking_id)
    if not obj:raise HTTPException(404,"Booking not found")
    return obj
@router.put("/{booking_id}",response_model=BookingResponse)
def update(booking_id:int,data:BookingUpdate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_booking(db,booking_id)
    if not obj:raise HTTPException(404,"Booking not found")
    try:return update_booking(db,obj,data,user.id)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
@router.patch("/{booking_id}/status",response_model=BookingResponse)
def status_update(booking_id:int,data:BookingStatusUpdate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_booking(db,booking_id)
    if not obj:raise HTTPException(404,"Booking not found")
    try:return change_status(db,obj,data.new_status,user.id,data.remarks)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
