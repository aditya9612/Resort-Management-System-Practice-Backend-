
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.housekeeping import HousekeepingTask
from app.schemas.housekeeping import (
    HousekeepingCreate,
    HousekeepingUpdate,
)


def generate_task_number(db: Session) -> str:
    last_task = (
        db.query(HousekeepingTask)
        .order_by(HousekeepingTask.id.desc())
        .first()
    )

    next_id = last_task.id + 1 if last_task else 1

    return f"HK-{datetime.now().year}-{next_id:05d}"


def create_housekeeping_task(
    db: Session,
    task_data: HousekeepingCreate,
    created_by: int
):
    task = HousekeepingTask(
        **task_data.model_dump(),
        created_by=created_by,
        task_number=generate_task_number(db)
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


def get_all_housekeeping_tasks(db: Session):
    return (
        db.query(HousekeepingTask)
        .order_by(HousekeepingTask.id.desc())
        .all()
    )


def get_housekeeping_task_by_id(
    db: Session,
    task_id: int
):
    return (
        db.query(HousekeepingTask)
        .filter(HousekeepingTask.id == task_id)
        .first()
    )


def update_housekeeping_task(
    db: Session,
    task_id: int,
    task_data: HousekeepingUpdate
):
    task = get_housekeeping_task_by_id(db, task_id)

    if not task:
        return None

    update_data = task_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)

    return task


def delete_housekeeping_task(
    db: Session,
    task_id: int
):
    task = get_housekeeping_task_by_id(db, task_id)

    if not task:
        return None

    db.delete(task)
    db.commit()

    return task
