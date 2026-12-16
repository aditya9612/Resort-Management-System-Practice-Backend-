
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.models.staff import Staff
from app.schemas.staff import StaffCreate, StaffUpdate


def create_staff(db: Session, staff: StaffCreate):
    existing = db.query(Staff).filter(
        Staff.email == staff.email
    ).first()

    if existing:
        raise HTTPException(status_code=409, detail="Email already exists")

    db_staff = Staff(**staff.model_dump())

    try:
        db.add(db_staff)
        db.commit()
        db.refresh(db_staff)
        return db_staff
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")


def get_all_staff(db: Session):
    return db.query(Staff).order_by(Staff.id).all()


def get_staff_by_id(db: Session, staff_id: int):
    return db.query(Staff).filter(Staff.id == staff_id).first()


def update_staff(db: Session, staff_id: int, staff_data: StaffUpdate):
    db_staff = get_staff_by_id(db, staff_id)

    if db_staff is None:
        return None

    update_data = staff_data.model_dump(exclude_unset=True)

    if "email" in update_data and update_data["email"] is not None:
        existing = db.query(Staff).filter(
            Staff.email == update_data["email"],
            Staff.id != staff_id
        ).first()

        if existing:
            raise HTTPException(status_code=409, detail="Email already exists")

    for key, value in update_data.items():
        setattr(db_staff, key, value)

    try:
        db.commit()
        db.refresh(db_staff)
        return db_staff
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")


def delete_staff(db: Session, staff_id: int):
    db_staff = get_staff_by_id(db, staff_id)

    if db_staff is None:
        return None

    db.delete(db_staff)
    db.commit()
    return True
