from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.refund import RefundCreate,RefundResponse,RefundStatusUpdate
from app.crud.refund import create_refund,list_refunds,update_refund_status
from app.models.refund import Refund
router=APIRouter(prefix="/refunds",tags=["Refunds"])
@router.post("/",response_model=RefundResponse,status_code=status.HTTP_201_CREATED)
def create(data:RefundCreate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    try:return create_refund(db,data,user.id)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
@router.get("/",response_model=list[RefundResponse])
def list_all(booking_id:int|None=None,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    return list_refunds(db,booking_id)


@router.patch("/{refund_id}/status",response_model=RefundResponse)
def update_status(refund_id:int,data:RefundStatusUpdate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=db.query(Refund).filter(Refund.id==refund_id).first()
    if not obj: raise HTTPException(404,"Refund not found")
    try: return update_refund_status(db,obj,data.refund_status)
    except ValueError as e:
        db.rollback()
        raise HTTPException(409,str(e))
