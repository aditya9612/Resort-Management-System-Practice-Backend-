from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.core.database import get_db
from app.models.guest import Guest
from app.schemas.guest import GuestCreate, GuestUpdate, GuestOut

router = APIRouter(prefix="/api/v1/guests", tags=["Guests"])

@router.post("", response_model=GuestOut, status_code=201)
def create_guest(payload: GuestCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Guest).where(Guest.email == payload.email)):
        raise HTTPException(status_code=409, detail="Email already registered")
    guest = Guest(**payload.model_dump())
    db.add(guest); db.commit(); db.refresh(guest)
    return guest

@router.get("", response_model=list[GuestOut])
def list_guests(db: Session = Depends(get_db)):
    return db.scalars(select(Guest).order_by(Guest.id.desc())).all()

@router.get("/{guest_id}", response_model=GuestOut)
def get_guest(guest_id: int, db: Session = Depends(get_db)):
    guest = db.get(Guest, guest_id)
    if not guest: raise HTTPException(status_code=404, detail="Guest not found")
    return guest

@router.put("/{guest_id}", response_model=GuestOut)
def update_guest(guest_id: int, payload: GuestUpdate, db: Session = Depends(get_db)):
    guest = db.get(Guest, guest_id)
    if not guest: raise HTTPException(status_code=404, detail="Guest not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(guest, key, value)
    db.commit(); db.refresh(guest)
    return guest

@router.delete("/{guest_id}")
def delete_guest(guest_id: int, db: Session = Depends(get_db)):
    guest = db.get(Guest, guest_id)
    if not guest: raise HTTPException(status_code=404, detail="Guest not found")
    if guest.bookings:
        raise HTTPException(status_code=409, detail="Guest has bookings; deletion is not allowed")
    db.delete(guest); db.commit()
    return {"message": "Guest deleted successfully"}
