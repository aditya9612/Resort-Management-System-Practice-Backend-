
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import staff as staff_crud
from app.schemas.staff import (
    StaffCreate,
    StaffUpdate,
    StaffResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/staff",
    tags=["Staff"],
)


# Create a new staff member (Admin only)
@router.post(
    "/",
    response_model=StaffResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_staff(
    staff_data: StaffCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    # Check duplicate email
    if staff_data.email:
        existing_staff = staff_crud.get_staff_by_email(
            db,
            staff_data.email,
        )

        if existing_staff:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Staff email already exists",
            )

    # Check whether user is already linked to another staff member
    if staff_data.user_id is not None:
        existing_user_link = (
            db.query(staff_crud.Staff)
            .filter(staff_crud.Staff.user_id == staff_data.user_id)
            .first()
        )

        if existing_user_link:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="This user is already linked to a staff member",
            )

    return staff_crud.create_staff(db, staff_data)


# Get all staff members (Admin only)
@router.get("/", response_model=list[StaffResponse])
def get_staff_members(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return staff_crud.get_staff_members(db, skip, limit)


# Get staff member by email (Admin only)
# Static route must be declared before dynamic ID route
@router.get("/by-email/{email}", response_model=StaffResponse)
def get_staff_by_email(
    email: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    staff = staff_crud.get_staff_by_email(db, email)

    if not staff:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff member not found",
        )

    return staff


# Get staff member by ID (Admin only)
@router.get("/{staff_id}", response_model=StaffResponse)
def get_staff_by_id(
    staff_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    staff = staff_crud.get_staff_by_id(db, staff_id)

    if not staff:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff member not found",
        )

    return staff


# Update staff information (Admin only)
@router.put("/{staff_id}", response_model=StaffResponse)
def update_staff(
    staff_id: int,
    staff_data: StaffUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    staff = staff_crud.get_staff_by_id(db, staff_id)

    if not staff:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff member not found",
        )

    # Check duplicate email
    if staff_data.email:
        existing_staff = staff_crud.get_staff_by_email(
            db,
            staff_data.email,
        )

        if existing_staff and existing_staff.id != staff_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Staff email already exists",
            )

    # Check duplicate user_id
    if staff_data.user_id is not None:
        existing_user_link = (
            db.query(staff_crud.Staff)
            .filter(staff_crud.Staff.user_id == staff_data.user_id)
            .first()
        )

        if existing_user_link and existing_user_link.id != staff_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="This user is already linked to another staff member",
            )

    return staff_crud.update_staff(db, staff, staff_data)


# Delete staff member (Admin only)
@router.delete(
    "/{staff_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_staff(
    staff_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    staff = staff_crud.get_staff_by_id(db, staff_id)

    if not staff:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Staff member not found",
        )

    staff_crud.delete_staff(db, staff)

    return None
