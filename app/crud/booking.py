from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from uuid import uuid4
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models.booking import Booking
from app.models.booking_status_history import BookingStatusHistory
from app.models.guest import Guest
from app.models.room import Room
from app.models.room_type import RoomType
from app.models.discount import Discount
from app.models.booking_discount import BookingDiscount
from app.models.booking_guest import BookingGuest

BLOCKING_STATUSES = {"PENDING", "CONFIRMED", "CHECKED_IN"}
CENT = Decimal("0.01")

def money(value):
    return Decimal(value).quantize(CENT, rounding=ROUND_HALF_UP)

def find_conflicts(db: Session, room_id, check_in, check_out, exclude_booking_id=None):
    q = db.query(Booking).filter(
        Booking.room_id == room_id,
        Booking.booking_status.notin_({"CANCELLED", "REJECTED", "EXPIRED", "CHECKED_OUT"}),
        Booking.check_in_date < check_out,
        Booking.check_out_date > check_in,
    )
    if exclude_booking_id is not None: q = q.filter(Booking.id != exclude_booking_id)
    return q.all()

def room_is_available(db, room_id, check_in, check_out, exclude_booking_id=None):
    room = db.query(Room).filter(Room.id == room_id).with_for_update().first()
    if not room: raise ValueError("Room not found")
    if str(room.status).lower() in {"maintenance", "inactive", "out_of_service"}:
        return False, []
    conflicts = find_conflicts(db, room_id, check_in, check_out, exclude_booking_id)
    return len(conflicts) == 0, conflicts

def apply_discount(db, discount_code, subtotal, today):
    if not discount_code: return None, Decimal("0.00")
    discount = db.query(Discount).filter(Discount.discount_code == discount_code.upper()).with_for_update().first()
    if not discount or not discount.is_active: raise ValueError("Invalid or inactive discount code")
    if not (discount.start_date <= today <= discount.end_date): raise ValueError("Discount code is outside its valid date range")
    if subtotal < discount.min_booking_amount: raise ValueError("Booking amount does not meet discount minimum")
    used = db.query(BookingDiscount).filter(BookingDiscount.discount_id == discount.id).count()
    if discount.usage_limit is not None and used >= discount.usage_limit: raise ValueError("Discount usage limit reached")
    if discount.discount_type == "PERCENTAGE":
        amount = subtotal * discount.discount_value / Decimal("100")
    else:
        amount = discount.discount_value
    if discount.max_discount_amount is not None: amount = min(amount, discount.max_discount_amount)
    amount = min(money(amount), subtotal)
    return discount, amount

def create_booking(db: Session, data, user_id: int):
    guest = db.query(Guest).filter(Guest.id == data.guest_id).first()
    if not guest: raise ValueError("Guest not found")
    room = db.query(Room).filter(Room.id == data.room_id).with_for_update().first()
    if not room: raise ValueError("Room not found")
    available, conflicts = room_is_available(db, data.room_id, data.check_in_date, data.check_out_date)
    if not available: raise ValueError("Room is not available for the selected dates")
    for gid in data.additional_guest_ids:
        if not db.query(Guest.id).filter(Guest.id == gid).first(): raise ValueError(f"Additional guest {gid} not found")
    nights = (data.check_out_date - data.check_in_date).days
    room_type = db.query(RoomType).filter(RoomType.id == room.room_type_id).first()
    if room_type is None:
        raise ValueError("Room type not found")
    if data.adults + data.children > room_type.capacity:
        raise ValueError(f"Guest count exceeds room capacity ({room_type.capacity})")
    price = money(data.price_per_night if data.price_per_night is not None else room_type.base_price)
    subtotal = money(price * nights)
    discount, discount_amount = apply_discount(db, data.discount_code, subtotal, date.today()) if data.discount_code else (None, Decimal("0.00"))
    tax = money(data.tax_amount)
    total = money(max(Decimal("0.00"), subtotal - discount_amount + tax))
    booking = Booking(
        booking_number=f"BK-{datetime.utcnow():%Y%m%d}-{uuid4().hex[:8].upper()}",
        guest_id=data.guest_id, room_id=data.room_id,
        check_in_date=data.check_in_date, check_out_date=data.check_out_date,
        adults=data.adults, children=data.children, number_of_nights=nights,
        price_per_night=price, subtotal=subtotal, discount_amount=discount_amount,
        tax_amount=tax, total_amount=total, special_requests=data.special_requests,
        created_by=user_id, booking_status="PENDING",
    )
    db.add(booking); db.flush()
    if discount:
        db.add(BookingDiscount(booking_id=booking.id, discount_id=discount.id, discount_amount=discount_amount))
    for gid in data.additional_guest_ids:
        db.add(BookingGuest(booking_id=booking.id, guest_id=gid, guest_type="ADULT"))
    db.add(BookingStatusHistory(booking_id=booking.id, old_status=None, new_status="PENDING", changed_by=user_id, remarks="Booking created"))
    db.commit(); db.refresh(booking); return booking

def list_bookings(db, skip=0, limit=100):
    return db.query(Booking).order_by(Booking.id.desc()).offset(skip).limit(limit).all()

def get_booking(db, booking_id):
    return db.query(Booking).filter(Booking.id == booking_id).first()

def update_booking(db, booking, data, user_id):
    values = data.model_dump(exclude_unset=True)
    check_in = values.get("check_in_date", booking.check_in_date)
    check_out = values.get("check_out_date", booking.check_out_date)
    if check_out <= check_in: raise ValueError("check_out_date must be after check_in_date")
    room_type = db.query(RoomType).join(Room, Room.room_type_id == RoomType.id).filter(Room.id == booking.room_id).first()
    adults = values.get("adults", booking.adults)
    children = values.get("children", booking.children)
    if room_type and adults + children > room_type.capacity:
        raise ValueError(f"Guest count exceeds room capacity ({room_type.capacity})")
    if "check_in_date" in values or "check_out_date" in values:
        available, _ = room_is_available(db, booking.room_id, check_in, check_out, booking.id)
        if not available: raise ValueError("Room is not available for the updated dates")
        nights = (check_out-check_in).days
        booking.number_of_nights = nights
        booking.subtotal = money(booking.price_per_night * nights)
        if booking.discounts:
            link = booking.discounts[0]
            discount = link.discount
            amount = booking.subtotal * discount.discount_value / Decimal("100") if discount.discount_type == "PERCENTAGE" else discount.discount_value
            if discount.max_discount_amount is not None:
                amount = min(amount, discount.max_discount_amount)
            booking.discount_amount = min(money(amount), booking.subtotal)
            link.discount_amount = booking.discount_amount
        else:
            booking.discount_amount = Decimal("0.00")
        booking.total_amount = money(max(Decimal("0"), booking.subtotal-booking.discount_amount+booking.tax_amount))
    for k,v in values.items(): setattr(booking,k,v)
    booking.updated_at = datetime.utcnow()
    db.commit(); db.refresh(booking); return booking

def change_status(db, booking, new_status, user_id, remarks=None):
    new_status = new_status.upper()
    allowed = {"PENDING","CONFIRMED","CHECKED_IN","CHECKED_OUT","CANCELLED","REJECTED"}
    if new_status not in allowed: raise ValueError("Invalid booking status")
    old = booking.booking_status
    if old == "CANCELLED": raise ValueError("Cancelled booking cannot change status")
    booking.booking_status = new_status
    db.add(BookingStatusHistory(booking_id=booking.id, old_status=old, new_status=new_status, changed_by=user_id, remarks=remarks))
    db.commit(); db.refresh(booking); return booking
