
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import staff_attendance as attendance_crud
from app.models.staff_attendance import StaffAttendance
from app.models.staff import Staff
from app.schemas.staff_attendance import (
    StaffAttendanceCreate,
    StaffAttendanceUpdate,
    StaffAttendanceResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/staff-attendance",
    tags=["Staff Attendance"],
)


# Create a new attendance record (Admin only)
@router.post(
    "/",
    response_model=StaffAttendanceResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_attendance(
    attendance_data: StaffAttendanceCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    # Check whether staff member exists
    existing_staff = (
        db.query(Staff)
        .filter(Staff.id == attendance_data.staff_id)
        .first()
    )

    if not existing_staff:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff member not found",
        )

    # Check duplicate attendance for the same staff and date
    existing_attendance = (
        db.query(StaffAttendance)
        .filter(
            StaffAttendance.staff_id == attendance_data.staff_id,
            StaffAttendance.attendance_date == attendance_data.attendance_date,
        )
        .first()
    )

    if existing_attendance:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Attendance already exists for this staff member on this date",
        )

    return attendance_crud.create_attendance(db, attendance_data)


# Get all attendance records (Admin only)
@router.get("/", response_model=list[StaffAttendanceResponse])
def get_attendances(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return attendance_crud.get_attendances(db, skip, limit)


# Get attendance records for a particular staff member (Admin only)
# Static route must be declared before dynamic ID route
@router.get(
    "/by-staff/{staff_id}",
    response_model=list[StaffAttendanceResponse],
)
def get_staff_attendance(
    staff_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    # Check whether staff member exists
    existing_staff = (
        db.query(Staff)
        .filter(Staff.id == staff_id)
        .first()
    )

    if not existing_staff:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff member not found",
        )

    return attendance_crud.get_staff_attendance(
        db,
        staff_id,
        skip,
        limit,
    )


# Get attendance by ID (Admin only)
@router.get(
    "/{attendance_id}",
    response_model=StaffAttendanceResponse,
)
def get_attendance_by_id(
    attendance_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    attendance = attendance_crud.get_attendance_by_id(
        db,
        attendance_id,
    )

    if not attendance:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attendance record not found",
        )

    return attendance


# Update an attendance record (Admin only)
@router.put(
    "/{attendance_id}",
    response_model=StaffAttendanceResponse,
)
def update_attendance(
    attendance_id: int,
    attendance_data: StaffAttendanceUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    attendance = attendance_crud.get_attendance_by_id(
        db,
        attendance_id,
    )

    if not attendance:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attendance record not found",
        )

    # Check duplicate staff/date combination
    update_data = attendance_data.model_dump(exclude_unset=True)

    new_date = update_data.get(
        "attendance_date",
        attendance.attendance_date,
    )

    new_staff_id = update_data.get(
        "staff_id",
        attendance.staff_id,
    )

    # Check whether new staff member exists if staff_id is changing
    if new_staff_id != attendance.staff_id:
        existing_staff = (
            db.query(Staff)
            .filter(Staff.id == new_staff_id)
            .first()
        )

        if not existing_staff:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Staff member not found",
            )

    existing_attendance = (
        db.query(StaffAttendance)
        .filter(
            StaffAttendance.staff_id == new_staff_id,
            StaffAttendance.attendance_date == new_date,
            StaffAttendance.id != attendance_id,
        )
        .first()
    )

    if existing_attendance:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Attendance already exists for this staff member on this date",
        )

    return attendance_crud.update_attendance(
        db,
        attendance,
        attendance_data,
    )


# Delete an attendance record (Admin only)
@router.delete(
    "/{attendance_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_attendance(
    attendance_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    attendance = attendance_crud.get_attendance_by_id(
        db,
        attendance_id,
    )

    if not attendance:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attendance record not found",
        )

    attendance_crud.delete_attendance(db, attendance)

    return None
