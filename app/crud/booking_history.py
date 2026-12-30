from sqlalchemy.orm import Session
from app.models.booking_status_history import BookingStatusHistory

def list_booking_history(db: Session, booking_id: int):
    return db.query(BookingStatusHistory).filter(BookingStatusHistory.booking_id==booking_id).order_by(BookingStatusHistory.changed_at.desc()).all()
