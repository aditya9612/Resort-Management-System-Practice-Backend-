
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.core.dependencies import get_current_admin_user
from app.models.user import User
from app.crud import checkin as checkin_crud
from app.schemas.checkin import (
    CheckinCreate,
    CheckinUpdate,
    CheckinResponse,
)

router = APIRouter(
    prefix="/checkins",
    tags=["Check-ins"]
)


@router.post(
    "/",
    response_model=CheckinResponse,
    status_code=status.HTTP_201_CREATED
)
def create_checkin(
    checkin_data: CheckinCreate,
    checked_in_by: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    try:
        return checkin_crud.create_checkin(
            db,
            checkin_data,
            checked_in_by
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/", response_model=list[CheckinResponse])
def get_all_checkins(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    return checkin_crud.get_all_checkins(db)


@router.get("/{checkin_id}", response_model=CheckinResponse)
def get_checkin(
    checkin_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    checkin = checkin_crud.get_checkin_by_id(db, checkin_id)

    if not checkin:
        raise HTTPException(
            status_code=404,
            detail="Check-in not found"
        )

    return checkin


@router.put("/{checkin_id}", response_model=CheckinResponse)
def update_checkin(
    checkin_id: int,
    checkin_data: CheckinUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    checkin = checkin_crud.update_checkin(
        db,
        checkin_id,
        checkin_data
    )

    if not checkin:
        raise HTTPException(
            status_code=404,
            detail="Check-in not found"
        )

    return checkin


@router.delete("/{checkin_id}")
def delete_checkin(
    checkin_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    checkin = checkin_crud.delete_checkin(db, checkin_id)

    if not checkin:
        raise HTTPException(
            status_code=404,
            detail="Check-in not found"
        )

    return {"message": "Check-in deleted successfully"}
