from datetime import date
from sqlalchemy.orm import Session
from app.models.discount import Discount

def create_discount(db, data):
    if db.query(Discount).filter(Discount.discount_code==data.discount_code.upper()).first(): raise ValueError("Discount code already exists")
    values=data.model_dump(); values["discount_code"]=values["discount_code"].upper()
    obj=Discount(**values); db.add(obj); db.commit(); db.refresh(obj); return obj

def list_discounts(db, active_only=False):
    q=db.query(Discount)
    if active_only: q=q.filter(Discount.is_active.is_(True))
    return q.order_by(Discount.id.desc()).all()

def get_discount(db, discount_id): return db.query(Discount).filter(Discount.id==discount_id).first()

def update_discount(db, obj, data):
    values=data.model_dump(exclude_unset=True)
    for k,v in values.items(): setattr(obj,k,v)
    if obj.end_date < obj.start_date: raise ValueError("end_date must be on or after start_date")
    db.commit(); db.refresh(obj); return obj

def delete_discount(db, obj):
    if obj.booking_links: raise ValueError("Discount is already applied to bookings and cannot be deleted")
    db.delete(obj); db.commit()
