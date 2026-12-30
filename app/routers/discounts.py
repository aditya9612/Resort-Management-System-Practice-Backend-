from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.resort_access import get_current_resort_staff
from app.schemas.discount import DiscountCreate,DiscountUpdate,DiscountResponse
from app.crud.discount import create_discount,list_discounts,get_discount,update_discount,delete_discount
router=APIRouter(prefix="/discounts",tags=["Discounts"])
@router.post("/",response_model=DiscountResponse,status_code=status.HTTP_201_CREATED)
def create(data:DiscountCreate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    try:return create_discount(db,data)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
@router.get("/",response_model=list[DiscountResponse])
def list_all(active_only:bool=False,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    return list_discounts(db,active_only)
@router.get("/{discount_id}",response_model=DiscountResponse)
def get_one(discount_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_discount(db,discount_id)
    if not obj:raise HTTPException(404,"Discount not found")
    return obj
@router.put("/{discount_id}",response_model=DiscountResponse)
def update(discount_id:int,data:DiscountUpdate,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_discount(db,discount_id)
    if not obj:raise HTTPException(404,"Discount not found")
    try:return update_discount(db,obj,data)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
@router.delete("/{discount_id}",status_code=204)
def delete(discount_id:int,db:Session=Depends(get_db),user=Depends(get_current_resort_staff)):
    obj=get_discount(db,discount_id)
    if not obj:raise HTTPException(404,"Discount not found")
    try:delete_discount(db,obj)
    except ValueError as e:db.rollback();raise HTTPException(409,str(e))
