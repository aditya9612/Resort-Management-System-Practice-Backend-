from sqlalchemy.orm import Session

from app.models.staff_attendance import StaffAttendance
from app.schemas.staff_attendance import (
    StaffAttendanceCreate,
    StaffAttendanceUpdate,
)


# Create a new attendance record
def create_attendance(
    db: Session,
    attendance_data: StaffAttendanceCreate,
) -> StaffAttendance:

    new_attendance = StaffAttendance(
        staff_id=attendance_data.staff_id,
        attendance_date=attendance_data.attendance_date,
        check_in=attendance_data.check_in,
        check_out=attendance_data.check_out,
        status=attendance_data.status,
        remarks=attendance_data.remarks,
    )

    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)

    return new_attendance


# Get attendance by ID
def get_attendance_by_id(
    db: Session,
    attendance_id: int,
) -> StaffAttendance | None:

    return (
        db.query(StaffAttendance)
        .filter(StaffAttendance.id == attendance_id)
        .first()
    )


# Get attendance records for a particular staff member
def get_staff_attendance(
    db: Session,
    staff_id: int,
    skip: int = 0,
    limit: int = 100,
) -> list[StaffAttendance]:

    return (
        db.query(StaffAttendance)
        .filter(StaffAttendance.staff_id == staff_id)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Get all attendance records
def get_attendances(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[StaffAttendance]:

    return (
        db.query(StaffAttendance)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update an attendance record
def update_attendance(
    db: Session,
    attendance: StaffAttendance,
    attendance_data: StaffAttendanceUpdate,
) -> StaffAttendance:

    update_data = attendance_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(attendance, field, value)

    db.commit()
    db.refresh(attendance)

    return attendance


# Delete an attendance record
def delete_attendance(
    db: Session,
    attendance: StaffAttendance,
) -> None:

    db.delete(attendance)
    db.commit()