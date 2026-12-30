
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class HousekeepingBase(BaseModel):
    room_id: int = Field(gt=0)
    assigned_staff_id: int | None = Field(default=None, gt=0)
    task_type: str = Field(min_length=2, max_length=50)
    description: str | None = None
    priority: str = "NORMAL"
    task_status: str = "PENDING"
    assigned_at: datetime | None = None
    start_at: datetime | None = None
    completed_at: datetime | None = None
    remarks: str | None = None


class HousekeepingCreate(HousekeepingBase):
    pass


class HousekeepingUpdate(BaseModel):
    assigned_staff_id: int | None = Field(default=None, gt=0)
    task_type: str | None = Field(default=None, min_length=2, max_length=50)
    description: str | None = None
    priority: str | None = None
    task_status: str | None = None
    assigned_at: datetime | None = None
    start_at: datetime | None = None
    completed_at: datetime | None = None
    remarks: str | None = None


class HousekeepingResponse(HousekeepingBase):
    id: int
    task_number: str
    created_by: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
