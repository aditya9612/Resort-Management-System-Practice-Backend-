from app.models.booking_discount import BookingDiscount

def list_booking_discounts(db, booking_id):
    return db.query(BookingDiscount).filter(BookingDiscount.booking_id==booking_id).all()
