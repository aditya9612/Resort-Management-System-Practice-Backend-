from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.payment import PaymentCreate,PaymentResponse,PaymentStatusUpdate
from app.crud.payment import create_payment,list_payments,get_payment,outstanding_balance,update_payment_status
from app.crud.booking import get_booking
router=APIRouter(prefix="/payments",tags=["Payments"])
@router.post("/",response_model=PaymentResponse,status_code=status.HTTP_201_CREATED)
def create(data:PaymentCreate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    try:return create_payment(db,data,user.id)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
@router.get("/",response_model=list[PaymentResponse])
def list_all(booking_id:int|None=None,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    return list_payments(db,booking_id)
@router.get("/booking/{booking_id}/balance")
def balance(booking_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    booking=get_booking(db,booking_id)
    if not booking:raise HTTPException(404,"Booking not found")
    return {"booking_id":booking_id,"total_amount":booking.total_amount,"outstanding_balance":outstanding_balance(db,booking)}
@router.get("/{payment_id}",response_model=PaymentResponse)
def get_one(payment_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_payment(db,payment_id)
    if not obj:raise HTTPException(404,"Payment not found")
    return obj


@router.patch("/{payment_id}/status",response_model=PaymentResponse)
def update_status(payment_id:int,data:PaymentStatusUpdate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_payment(db,payment_id)
    if not obj: raise HTTPException(404,"Payment not found")
    try: return update_payment_status(db,obj,data.payment_status)
    except ValueError as e:
        db.rollback()
        raise HTTPException(409,str(e))
