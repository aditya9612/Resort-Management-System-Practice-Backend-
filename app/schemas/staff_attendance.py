from datetime import date, datetime, time

from pydantic import BaseModel, ConfigDict, Field


# Schema for creating staff attendance
class StaffAttendanceCreate(BaseModel):
    staff_id: int
    attendance_date: date
    check_in: time | None = None
    check_out: time | None = None
    status: str = Field(default="present", max_length=20)
    remarks: str | None = None


# Schema for updating staff attendance
class StaffAttendanceUpdate(BaseModel):
    attendance_date: date | None = None
    check_in: time | None = None
    check_out: time | None = None
    status: str | None = Field(default=None, max_length=20)
    remarks: str | None = None


# Schema for returning staff attendance
class StaffAttendanceResponse(BaseModel):
    id: int
    staff_id: int
    attendance_date: date
    check_in: time | None
    check_out: time | None
    status: str
    remarks: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)