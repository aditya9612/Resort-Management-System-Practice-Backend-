
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import housekeeping as housekeeping_crud
from app.schemas.housekeeping import (
    HousekeepingCreate,
    HousekeepingUpdate,
    HousekeepingResponse,
)
from app.core.dependencies import get_current_admin_user
from app.models.user import User

router = APIRouter(
    prefix="/housekeeping",
    tags=["Housekeeping"]
)


@router.post(
    "/",
    response_model=HousekeepingResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(
    task_data: HousekeepingCreate,
    created_by: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    return housekeeping_crud.create_housekeeping_task(
        db,
        task_data,
        created_by
    )


@router.get("/", response_model=list[HousekeepingResponse])
def get_all_tasks(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    return housekeeping_crud.get_all_housekeeping_tasks(db)


@router.get("/{task_id}", response_model=HousekeepingResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    task = housekeeping_crud.get_housekeeping_task_by_id(
        db,
        task_id
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Housekeeping task not found"
        )

    return task


@router.put("/{task_id}", response_model=HousekeepingResponse)
def update_task(
    task_id: int,
    task_data: HousekeepingUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    task = housekeeping_crud.update_housekeeping_task(
        db,
        task_id,
        task_data
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Housekeeping task not found"
        )

    return task


@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    task = housekeeping_crud.delete_housekeeping_task(
        db,
        task_id
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Housekeeping task not found"
        )

    return {"message": "Housekeeping task deleted successfully"}
