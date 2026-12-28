
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


BookingStatus = Literal[
    "PENDING",
    "CONFIRMED",
    "CHECKED_IN",
    "CHECKED_OUT",
    "CANCELLED"
]


class BookingHistoryCreate(BaseModel):
    booking_id: int = Field(gt=0)
    old_status: BookingStatus | None = None
    new_status: BookingStatus
    changed_by: int = Field(gt=0)
    remarks: str | None = None


class BookingHistoryResponse(BaseModel):
    id: int
    booking_id: int
    old_status: str | None
    new_status: str
    changed_by: int
    remarks: str | None
    changed_at: datetime

    model_config = ConfigDict(from_attributes=True)
