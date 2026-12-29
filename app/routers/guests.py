from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.guest import GuestCreate, GuestUpdate, GuestResponse
from app.crud.guest import create_guest, list_guests, get_guest, update_guest, delete_guest

router=APIRouter(prefix="/guests",tags=["Guests"])
@router.post("/",response_model=GuestResponse,status_code=status.HTTP_201_CREATED)
def create(data:GuestCreate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    try:return create_guest(db,data)
    except ValueError as e:
        db.rollback()
        raise HTTPException(status_code=409, detail=str(e))
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email or phone number already exists")
@router.get("/",response_model=list[GuestResponse])
def list_all(skip:int=Query(0,ge=0),limit:int=Query(100,ge=1,le=500),db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    return list_guests(db,skip,limit)
@router.get("/{guest_id}",response_model=GuestResponse)
def get_one(guest_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_guest(db,guest_id)
    if not obj:raise HTTPException(404,"Guest not found")
    return obj
@router.put("/{guest_id}",response_model=GuestResponse)
def update(guest_id:int,data:GuestUpdate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_guest(db,guest_id)
    if not obj:raise HTTPException(404,"Guest not found")
    try:return update_guest(db,obj,data)
    except ValueError as e:
        db.rollback()
        raise HTTPException(status_code=409, detail=str(e))
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email or phone number already exists")
@router.delete("/{guest_id}",status_code=204)
def delete(guest_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_guest(db,guest_id)
    if not obj:raise HTTPException(404,"Guest not found")
    try:delete_guest(db,obj)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
