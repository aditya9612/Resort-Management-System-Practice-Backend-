
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.staff import (
    StaffCreate,
    StaffUpdate,
    StaffResponse
)

from app.crud.staff import (
    create_staff,
    get_staff_members,
    get_staff,
    update_staff,
    delete_staff
)


router = APIRouter(
    prefix="/staff",
    tags=["Staff"]
)


@router.post("/", response_model=StaffResponse, status_code=201)
def create_staff_api(
    data: StaffCreate,
    db: Session = Depends(get_db)
):
    return create_staff(db, data)


@router.get("/", response_model=list[StaffResponse])
def get_staff_api(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return get_staff_members(db, skip, limit)


@router.get("/{staff_id}", response_model=StaffResponse)
def get_staff_by_id_api(
    staff_id: int,
    db: Session = Depends(get_db)
):
    staff = get_staff(db, staff_id)

    if staff is None:
        raise HTTPException(404, "Staff not found")

    return staff


@router.put("/{staff_id}", response_model=StaffResponse)
def update_staff_api(
    staff_id: int,
    data: StaffUpdate,
    db: Session = Depends(get_db)
):
    return update_staff(db, staff_id, data)


@router.delete("/{staff_id}")
def delete_staff_api(
    staff_id: int,
    db: Session = Depends(get_db)
):
    return delete_staff(db, staff_id)
