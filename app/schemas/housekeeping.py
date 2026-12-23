
from datetime import date, datetime
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field


TaskType = Literal[
    "REGULAR_CLEANING",
    "DEEP_CLEANING",
    "CHECKOUT_CLEANING",
    "MAINTENANCE_CLEANING",
    "ROOM_INSPECTION"
]

Priority = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
    "URGENT"
]

TaskStatus = Literal[
    "PENDING",
    "ASSIGNED",
    "IN_PROGRESS",
    "COMPLETED",
    "CANCELLED"
]


class HousekeepingCreate(BaseModel):

    task_number: str = Field(..., min_length=1, max_length=30)

    room_id: int = Field(..., gt=0)

    assigned_to: Optional[int] = Field(default=None, gt=0)

    task_type: TaskType = "REGULAR_CLEANING"

    priority: Priority = "MEDIUM"

    scheduled_date: date

    instructions: Optional[str] = None


class HousekeepingUpdate(BaseModel):

    assigned_to: Optional[int] = Field(default=None, gt=0)

    task_type: Optional[TaskType] = None

    priority: Optional[Priority] = None

    status: Optional[TaskStatus] = None

    scheduled_date: Optional[date] = None

    started_at: Optional[datetime] = None

    completed_at: Optional[datetime] = None

    instructions: Optional[str] = None

    remarks: Optional[str] = None


class HousekeepingResponse(BaseModel):

    id: int
    task_number: str
    room_id: int
    assigned_to: Optional[int]

    task_type: str
    priority: str
    status: str

    scheduled_date: date

    started_at: Optional[datetime]
    completed_at: Optional[datetime]

    instructions: Optional[str]
    remarks: Optional[str]

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
