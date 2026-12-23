
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.staff import Staff
from app.schemas.staff import StaffCreate, StaffUpdate


def create_staff(db: Session, data: StaffCreate):

    existing = db.query(Staff).filter(
        (Staff.staff_number == data.staff_number) |
        (Staff.email == data.email)
    ).first()

    if existing:
        raise HTTPException(409, "Staff number or email already exists")

    staff = Staff(**data.model_dump())

    db.add(staff)
    db.commit()
    db.refresh(staff)

    return staff


def get_staff_members(db: Session, skip: int = 0, limit: int = 100):

    return db.query(Staff).offset(skip).limit(limit).all()


def get_staff(db: Session, staff_id: int):

    return db.query(Staff).filter(
        Staff.id == staff_id
    ).first()


def update_staff(db: Session, staff_id: int, data: StaffUpdate):

    staff = get_staff(db, staff_id)

    if not staff:
        raise HTTPException(404, "Staff not found")

    update_data = data.model_dump(exclude_unset=True)

    if "email" in update_data and update_data["email"] is not None:

        existing = db.query(Staff).filter(
            Staff.email == update_data["email"],
            Staff.id != staff_id
        ).first()

        if existing:
            raise HTTPException(409, "Email already exists")

    for key, value in update_data.items():
        setattr(staff, key, value)

    db.commit()
    db.refresh(staff)

    return staff


def delete_staff(db: Session, staff_id: int):

    staff = get_staff(db, staff_id)

    if not staff:
        raise HTTPException(404, "Staff not found")

    db.delete(staff)
    db.commit()

    return {"message": "Staff deleted successfully"}
