
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Schema for creating a new user
class UserCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=150)
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    password: str = Field(..., min_length=8, max_length=128)
    phone: str | None = Field(default=None, max_length=20)


# Schema for updating user information
class UserUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=150)
    email: EmailStr | None = None
    username: str | None = Field(default=None, min_length=3, max_length=100)
    phone: str | None = Field(default=None, max_length=20)
    is_active: bool | None = None


# Schema for returning user information
class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    username: str
    phone: str | None
    is_active: bool
    is_superuser: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
