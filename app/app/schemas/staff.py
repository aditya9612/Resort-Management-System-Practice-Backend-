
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
