
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Optional


# Common Guest Fields
class GuestBase(BaseModel):

    first_name: str = Field(..., min_length=2, max_length=100)
    last_name: str = Field(..., min_length=2, max_length=100)

    email: Optional[EmailStr] = None
    phone: str = Field(..., min_length=10, max_length=20)

    id_proof_type: Optional[str] = None
    id_proof_number: Optional[str] = None

    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None


# Schema for Creating Guest
class GuestCreate(GuestBase):
    pass


# Schema for Updating Guest
class GuestUpdate(BaseModel):

    first_name: Optional[str] = Field(None, min_length=2, max_length=100)
    last_name: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=10, max_length=20)

    id_proof_type: Optional[str] = None
    id_proof_number: Optional[str] = None

    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None


# Schema for API Response
class GuestResponse(GuestBase):

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
