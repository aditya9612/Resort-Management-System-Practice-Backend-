from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.staff import Staff
from app.schemas.staff import StaffCreate, StaffUpdate


def create_staff(db: Session, data: StaffCreate):
    # Support staff_number-based creation (resort operations module)
    if data.staff_number:
        existing = db.query(Staff).filter(
            (Staff.staff_number == data.staff_number)
            | (Staff.email == data.email)
        ).first()

        if existing:
            raise HTTPException(409, "Staff number or email already exists")

        staff = Staff(**data.model_dump())
        db.add(staff)
        db.commit()
        db.refresh(staff)
        return staff

    # Support full_name-based creation (hotel management module)
    db_staff = Staff(
        full_name=data.full_name,
        email=data.email,
        phone=data.phone,
        designation=data.designation,
        department=data.department,
        joining_date=data.joining_date,
        salary=data.salary,
        status=data.status,
    )

    db.add(db_staff)
    db.commit()
    db.refresh(db_staff)
    return db_staff


def get_staff_members(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Staff).offset(skip).limit(limit).all()


def get_all_staff(db: Session):
    return db.query(Staff).all()


def get_staff(db: Session, staff_id: int):
    return db.query(Staff).filter(Staff.id == staff_id).first()


def get_staff_by_id(db: Session, staff_id: int):
    return db.query(Staff).filter(Staff.id == staff_id).first()


def update_staff(
    db: Session,
    staff_or_id: int | Staff,
    data: StaffUpdate,
):
    if isinstance(staff_or_id, int):
        staff = get_staff(db, staff_or_id)
        if not staff:
            raise HTTPException(404, "Staff not found")

        update_data = data.model_dump(exclude_unset=True)

        if "email" in update_data and update_data["email"] is not None:
            existing = db.query(Staff).filter(
                Staff.email == update_data["email"],
                Staff.id != staff_or_id,
            ).first()
            if existing:
                raise HTTPException(409, "Email already exists")

        for key, value in update_data.items():
            setattr(staff, key, value)

        db.commit()
        db.refresh(staff)
        return staff

    db_staff = staff_or_id
    for key, value in data.model_dump(exclude_unset=True).items():
        if value is not None:
            setattr(db_staff, key, value)

    db.commit()
    db.refresh(db_staff)
    return db_staff


def delete_staff(db: Session, staff_or_id: int | Staff):
    if isinstance(staff_or_id, int):
        staff = get_staff(db, staff_or_id)
        if not staff:
            raise HTTPException(404, "Staff not found")

        db.delete(staff)
        db.commit()
        return {"message": "Staff deleted successfully"}

    db.delete(staff_or_id)
    db.commit()
    return True
