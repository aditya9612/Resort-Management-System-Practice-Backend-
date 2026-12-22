
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.housekeeping import (
    HousekeepingCreate,
    HousekeepingUpdate,
    HousekeepingResponse
)

from app.crud.housekeeping import (
    create_housekeeping_task,
    get_housekeeping_tasks,
    get_housekeeping_task,
    update_housekeeping_task,
    delete_housekeeping_task
)


router = APIRouter(
    prefix="/housekeeping",
    tags=["Housekeeping"]
)


@router.post("/", response_model=HousekeepingResponse, status_code=201)
def create_task_api(
    data: HousekeepingCreate,
    db: Session = Depends(get_db)
):
    return create_housekeeping_task(db, data)


@router.get("/", response_model=list[HousekeepingResponse])
def get_tasks_api(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return get_housekeeping_tasks(db, skip, limit)


@router.get("/{task_id}", response_model=HousekeepingResponse)
def get_task_api(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = get_housekeeping_task(db, task_id)

    if task is None:
        raise HTTPException(404, "Housekeeping task not found")

    return task


@router.put("/{task_id}", response_model=HousekeepingResponse)
def update_task_api(
    task_id: int,
    data: HousekeepingUpdate,
    db: Session = Depends(get_db)
):
    return update_housekeeping_task(db, task_id, data)


@router.delete("/{task_id}")
def delete_task_api(
    task_id: int,
    db: Session = Depends(get_db)
):
    return delete_housekeeping_task(db, task_id)
