from sqlalchemy.orm import Session

from app.models.staff import Staff
from app.schemas.staff import StaffCreate, StaffUpdate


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

    return db.query(Staff).filter(
        Staff.id == staff_id
    ).first()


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