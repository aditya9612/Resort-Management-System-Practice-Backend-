
from datetime import datetime

from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.housekeeping import HousekeepingTask
from app.models.room import Room
from app.models.staff import Staff
from app.schemas.housekeeping import (
    HousekeepingCreate,
    HousekeepingUpdate
)


def create_housekeeping_task(db: Session, data: HousekeepingCreate):

    existing = db.query(HousekeepingTask).filter(
        HousekeepingTask.task_number == data.task_number
    ).first()

    if existing:
        raise HTTPException(409, "Task number already exists")

    room = db.query(Room).filter(
        Room.id == data.room_id
    ).first()

    if not room:
        raise HTTPException(404, "Room not found")

    if data.assigned_to is not None:

        staff = db.query(Staff).filter(
            Staff.id == data.assigned_to
        ).first()

        if not staff:
            raise HTTPException(404, "Staff not found")

    task = HousekeepingTask(**data.model_dump())

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


def get_housekeeping_tasks(db: Session, skip: int = 0, limit: int = 100):

    return db.query(HousekeepingTask).offset(skip).limit(limit).all()


def get_housekeeping_task(db: Session, task_id: int):

    return db.query(HousekeepingTask).filter(
        HousekeepingTask.id == task_id
    ).first()


def update_housekeeping_task(db: Session, task_id: int, data: HousekeepingUpdate):

    task = get_housekeeping_task(db, task_id)

    if not task:
        raise HTTPException(404, "Housekeeping task not found")

    update_data = data.model_dump(exclude_unset=True)

    if "assigned_to" in update_data and update_data["assigned_to"] is not None:

        staff = db.query(Staff).filter(
            Staff.id == update_data["assigned_to"]
        ).first()

        if not staff:
            raise HTTPException(404, "Staff not found")

    if "status" in update_data:

        if update_data["status"] == "IN_PROGRESS" and not task.started_at:
            update_data["started_at"] = datetime.now()

        if update_data["status"] == "COMPLETED":
            update_data["completed_at"] = datetime.now()

    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task


def delete_housekeeping_task(db: Session, task_id: int):

    task = get_housekeeping_task(db, task_id)

    if not task:
        raise HTTPException(404, "Housekeeping task not found")

    db.delete(task)
    db.commit()

    return {"message": "Housekeeping task deleted successfully"}
