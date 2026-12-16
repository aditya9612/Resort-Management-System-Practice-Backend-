from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class StaffCreate(BaseModel):

    staff_number: Optional[str] = Field(None, min_length=1, max_length=30)
    full_name: Optional[str] = Field(None, min_length=2, max_length=100)

    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)

    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=1, max_length=20)

    designation: str = Field(..., min_length=1, max_length=100)
    department: Optional[str] = None

    hire_date: Optional[date] = None
    joining_date: Optional[date] = None

    salary: Optional[Decimal] = Field(default=None, ge=0)
    status: str = "ACTIVE"
    is_active: bool = True


class StaffUpdate(BaseModel):

    full_name: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    designation: Optional[str] = None
    department: Optional[str] = None
    hire_date: Optional[date] = None
    joining_date: Optional[date] = None
    salary: Optional[Decimal] = Field(default=None, ge=0)
    status: Optional[str] = None
    is_active: Optional[bool] = None


class StaffResponse(BaseModel):

    id: int
    staff_number: Optional[str] = None
    full_name: Optional[str] = None

    first_name: Optional[str] = None
    last_name: Optional[str] = None

    email: Optional[str] = None
    phone: Optional[str] = None

    designation: str
    department: Optional[str] = None

    hire_date: Optional[date] = None
    joining_date: Optional[date] = None
    salary: Optional[Decimal] = None

    status: str = "ACTIVE"
    is_active: bool = True

    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
