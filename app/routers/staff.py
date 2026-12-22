from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.depends import get_db, get_current_admin
from app.models.user import User
from app.schemas.staff import StaffCreate, StaffUpdate, StaffResponse
from app.crud import staff

router = APIRouter(
    prefix="/staff",
    tags=["Staff"],
    dependencies=[Depends(get_current_admin)]
)


# Create Staff
@router.post("/", response_model=StaffResponse)
def create_staff_api(
    staff_data: StaffCreate,
    db: Session = Depends(get_db)
):
    return staff.create_staff(db, staff_data)


# Get All Staff
@router.get("/", response_model=list[StaffResponse])
def get_all_staff_api(db: Session = Depends(get_db)):
    return staff.get_all_staff(db)


# Get Staff By ID
@router.get("/{staff_id}", response_model=StaffResponse)
def get_staff_by_id_api(
    staff_id: int,
    db: Session = Depends(get_db)
):
    db_staff = staff.get_staff_by_id(db, staff_id)

    if db_staff is None:
        raise HTTPException(
            status_code=404,
            detail="Staff not found"
        )

    return db_staff


# Update Staff
@router.put("/{staff_id}", response_model=StaffResponse)
def update_staff_api(
    staff_id: int,
    staff_data: StaffUpdate,
    db: Session = Depends(get_db)
):
    db_staff = staff.get_staff_by_id(db, staff_id)

    if db_staff is None:
        raise HTTPException(
            status_code=404,
            detail="Staff not found"
        )

    return staff.update_staff(db, db_staff, staff_data)


# Delete Staff
@router.delete("/{staff_id}")
def delete_staff_api(
    staff_id: int,
    db: Session = Depends(get_db)
):
    db_staff = staff.get_staff_by_id(db, staff_id)

    if db_staff is None:
        raise HTTPException(
            status_code=404,
            detail="Staff not found"
        )

    staff.delete_staff(db, db_staff)

    return {"message": "Staff deleted successfully"}