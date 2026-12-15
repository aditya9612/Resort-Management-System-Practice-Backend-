
<<<<<<< HEAD
from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, EmailStr


class StaffCreate(BaseModel):

    staff_number: str = Field(..., min_length=1, max_length=30)

    first_name: str = Field(..., min_length=1, max_length=100)

    last_name: str = Field(..., min_length=1, max_length=100)

    email: Optional[EmailStr] = None

    phone: str = Field(..., min_length=1, max_length=20)

    designation: str = Field(..., min_length=1, max_length=100)

    department: Optional[str] = None

    hire_date: Optional[date] = None

    salary: Optional[Decimal] = Field(default=None, ge=0)

    is_active: bool = True


class StaffUpdate(BaseModel):

    first_name: Optional[str] = None

    last_name: Optional[str] = None

    email: Optional[EmailStr] = None

    phone: Optional[str] = None

    designation: Optional[str] = None

    department: Optional[str] = None

    hire_date: Optional[date] = None

    salary: Optional[Decimal] = Field(default=None, ge=0)

    is_active: Optional[bool] = None


class StaffResponse(BaseModel):

    id: int
    staff_number: str

    first_name: str
    last_name: str

    email: Optional[str]
    phone: str

    designation: str
    department: Optional[str]

    hire_date: Optional[date]
    salary: Optional[Decimal]

    is_active: bool

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
=======
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import date, datetime


# Create Staff Schema
class StaffCreate(BaseModel):

    full_name: str = Field(..., min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    designation: str
    department: str
    joining_date: date
    salary: float = Field(..., gt=0)
    status: str = "ACTIVE"


# Update Staff Schema
class StaffUpdate(BaseModel):

    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    designation: Optional[str] = None
    department: Optional[str] = None
    joining_date: Optional[date] = None
    salary: Optional[float] = None
    status: Optional[str] = None


# Staff Response Schema
class StaffResponse(BaseModel):

    id: int
    full_name: str
    email: Optional[EmailStr]
    phone: Optional[str]
    designation: str
    department: str
    joining_date: date
    salary: float
    status: str
    created_at: datetime
    updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
>>>>>>> origin/snehal
