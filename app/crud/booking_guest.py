from sqlalchemy.orm import Session
from app.models.booking_guest import BookingGuest
from app.models.booking import Booking
from app.models.guest import Guest

def add_booking_guest(db: Session, data):
    if not db.query(Booking.id).filter(Booking.id==data.booking_id).first(): raise ValueError("Booking not found")
    if not db.query(Guest.id).filter(Guest.id==data.guest_id).first(): raise ValueError("Guest not found")
    obj=BookingGuest(**data.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj

def list_booking_guests(db, booking_id):
    return db.query(BookingGuest).filter(BookingGuest.booking_id==booking_id).all()

def remove_booking_guest(db, link_id):
    obj=db.query(BookingGuest).filter(BookingGuest.id==link_id).first()
    if not obj: return False
    db.delete(obj); db.commit(); return True
