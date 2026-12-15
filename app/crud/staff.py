<<<<<<< HEAD

from sqlalchemy.orm import Session
from fastapi import HTTPException
=======
from sqlalchemy.orm import Session
>>>>>>> origin/snehal

from app.models.staff import Staff
from app.schemas.staff import StaffCreate, StaffUpdate


<<<<<<< HEAD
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
=======
# 1. Create Staff
def create_staff(db: Session, staff: StaffCreate):

    db_staff = Staff(
        full_name=staff.full_name,
        email=staff.email,
        phone=staff.phone,
        designation=staff.designation,
        department=staff.department,
        joining_date=staff.joining_date,
        salary=staff.salary,
        status=staff.status
    )

    db.add(db_staff)
    db.commit()
    db.refresh(db_staff)

    return db_staff


# 2. Get All Staff
def get_all_staff(db: Session):

    return db.query(Staff).all()


# 3. Get Staff By ID
def get_staff_by_id(db: Session, staff_id: int):
>>>>>>> origin/snehal

    return db.query(Staff).filter(
        Staff.id == staff_id
    ).first()


<<<<<<< HEAD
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
=======
# 4. Update Staff
def update_staff(db: Session, db_staff: Staff, staff: StaffUpdate):

    if staff.full_name is not None:
        db_staff.full_name = staff.full_name

    if staff.email is not None:
        db_staff.email = staff.email

    if staff.phone is not None:
        db_staff.phone = staff.phone

    if staff.designation is not None:
        db_staff.designation = staff.designation

    if staff.department is not None:
        db_staff.department = staff.department

    if staff.joining_date is not None:
        db_staff.joining_date = staff.joining_date

    if staff.salary is not None:
        db_staff.salary = staff.salary

    if staff.status is not None:
        db_staff.status = staff.status

    db.commit()
    db.refresh(db_staff)

    return db_staff


# 5. Delete Staff
def delete_staff(db: Session, db_staff: Staff):

    db.delete(db_staff)
    db.commit()

    return True
>>>>>>> origin/snehal
