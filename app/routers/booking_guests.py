from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.booking_guest import BookingGuestCreate, BookingGuestResponse
from app.crud.booking_guest import add_booking_guest,list_booking_guests,remove_booking_guest
router=APIRouter(prefix="/booking-guests",tags=["Booking Guests"])
@router.post("/",response_model=BookingGuestResponse,status_code=status.HTTP_201_CREATED)
def add(data:BookingGuestCreate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    try:return add_booking_guest(db,data)
    except ValueError as e:db.rollback();raise HTTPException(404,str(e))
@router.get("/{booking_id}",response_model=list[BookingGuestResponse])
def list_for_booking(booking_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    return list_booking_guests(db,booking_id)
@router.delete("/{link_id}",status_code=204)
def remove(link_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    if not remove_booking_guest(db,link_id):raise HTTPException(404,"Booking guest link not found")
