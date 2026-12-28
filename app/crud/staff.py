from sqlalchemy.orm import Session

from app.models.staff import Staff
from app.schemas.staff import StaffCreate, StaffUpdate


# Create a new staff member
def create_staff(db: Session, staff_data: StaffCreate) -> Staff:

    new_staff = Staff(
        full_name=staff_data.full_name,
        email=staff_data.email,
        phone=staff_data.phone,
        designation=staff_data.designation,
        department_id=staff_data.department_id,
        user_id=staff_data.user_id,
        joining_date=staff_data.joining_date,
        salary=staff_data.salary,
        address=staff_data.address,
    )

    db.add(new_staff)
    db.commit()
    db.refresh(new_staff)

    return new_staff


# Get staff by ID
def get_staff_by_id(db: Session, staff_id: int) -> Staff | None:

    return db.query(Staff).filter(Staff.id == staff_id).first()


# Get staff by email
def get_staff_by_email(db: Session, email: str) -> Staff | None:

    return db.query(Staff).filter(Staff.email == email).first()


# Get all staff members
def get_staff_members(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Staff]:

    return (
        db.query(Staff)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update staff information
def update_staff(
    db: Session,
    staff: Staff,
    staff_data: StaffUpdate,
) -> Staff:

    update_data = staff_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(staff, field, value)

    db.commit()
    db.refresh(staff)

    return staff


# Delete staff member
def delete_staff(db: Session, staff: Staff) -> None:

    db.delete(staff)
    db.commit()