
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud.staff import (
    create_staff,
    get_all_staff,
    get_staff_by_id,
    update_staff,
    delete_staff
)
from app.schemas.staff import StaffCreate, StaffUpdate, StaffOut


router = APIRouter(prefix="/api/v1/staff", tags=["Staff"])


@router.post("", response_model=StaffOut, status_code=201)
def add_staff(payload: StaffCreate, db: Session = Depends(get_db)):
    return create_staff(db, payload)


@router.get("", response_model=list[StaffOut])
def list_staff(db: Session = Depends(get_db)):
    return get_all_staff(db)


@router.get("/{staff_id}", response_model=StaffOut)
def get_staff(staff_id: int, db: Session = Depends(get_db)):
    staff = get_staff_by_id(db, staff_id)

    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")

    return staff


@router.put("/{staff_id}", response_model=StaffOut)
def edit_staff(
    staff_id: int,
    payload: StaffUpdate,
    db: Session = Depends(get_db)
):
    staff = update_staff(db, staff_id, payload)

    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")

    return staff


@router.delete("/{staff_id}")
def remove_staff(staff_id: int, db: Session = Depends(get_db)):
    deleted = delete_staff(db, staff_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Staff not found")

    return {"message": "Staff deleted successfully"}
