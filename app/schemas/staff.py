
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class StaffCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(max_length=120)
    phone: Optional[str] = None
    role: str = Field(min_length=2, max_length=50)
    is_active: bool = True


class StaffUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    email: Optional[str] = Field(default=None, max_length=120)
    phone: Optional[str] = None
    role: Optional[str] = Field(default=None, min_length=2, max_length=50)
    is_active: Optional[bool] = None


class StaffOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    phone: Optional[str] = None
    role: str
    is_active: bool
