from sqlalchemy.orm import Session
from app.models.guest import Guest

def create_guest(db: Session, data):
    if data.email:
        existing = db.query(Guest).filter(Guest.email == str(data.email).lower()).first()
        if existing:
            raise ValueError("Email already exists")
    existing = db.query(Guest).filter(Guest.phone == data.phone).first()
    if existing:
        raise ValueError("Phone number already exists")

    obj = Guest(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj); return obj

def list_guests(db: Session, skip=0, limit=100):
    return db.query(Guest).order_by(Guest.id.desc()).offset(skip).limit(limit).all()

def get_guest(db: Session, guest_id: int):
    return db.query(Guest).filter(Guest.id == guest_id).first()

def update_guest(db: Session, obj: Guest, data):
    values = data.model_dump(exclude_unset=True)
    if "email" in values and values["email"]:
        email = str(values["email"]).lower()
        existing = db.query(Guest).filter(Guest.email == email, Guest.id != obj.id).first()
        if existing:
            raise ValueError("Email already exists")
        values["email"] = email
    if "phone" in values and values["phone"]:
        existing = db.query(Guest).filter(Guest.phone == values["phone"], Guest.id != obj.id).first()
        if existing:
            raise ValueError("Phone number already exists")

    for key, value in values.items(): setattr(obj, key, value)
    db.commit(); db.refresh(obj); return obj

def delete_guest(db: Session, obj: Guest):
    if obj.bookings or obj.booking_links:
        raise ValueError("Guest cannot be deleted because booking records depend on this guest")
    db.delete(obj); db.commit()
