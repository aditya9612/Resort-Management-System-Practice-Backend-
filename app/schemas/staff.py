from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


# Schema for creating staff
class StaffCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=150)
    email: str | None = None
    phone: str = Field(..., min_length=10, max_length=20)
    designation: str = Field(..., min_length=2, max_length=100)
    department_id: int
    user_id: int | None = None
    joining_date: date
    salary: Decimal = Field(..., gt=0)
    address: str | None = None


# Schema for updating staff
class StaffUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=150)
    email: str | None = None
    phone: str | None = Field(default=None, min_length=10, max_length=20)
    designation: str | None = Field(default=None, min_length=2, max_length=100)
    department_id: int | None = None
    user_id: int | None = None
    joining_date: date | None = None
    salary: Decimal | None = Field(default=None, gt=0)
    address: str | None = None
    is_active: bool | None = None


# Schema for returning staff information
class StaffResponse(BaseModel):
    id: int
    full_name: str
    email: str | None
    phone: str
    designation: str
    department_id: int
    user_id: int | None
    joining_date: date
    salary: Decimal
    address: str | None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)