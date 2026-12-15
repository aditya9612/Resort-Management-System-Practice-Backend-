<<<<<<< HEAD

from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field
)


# Common Guest Fields
class GuestBase(BaseModel):

    full_name: Optional[str] = Field(
        None,
        min_length=2,
        max_length=120
    )

    first_name: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    last_name: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    email: Optional[EmailStr] = None

    phone: str = Field(
        ...,
        min_length=7,
        max_length=20
    )

    id_proof_type: Optional[str] = None
    id_proof_number: Optional[str] = None

    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None


# Guest Create
class GuestCreate(GuestBase):
    pass


# Guest Update
class GuestUpdate(BaseModel):

    full_name: Optional[str] = Field(
        None,
        min_length=2,
        max_length=120
    )

    first_name: Optional[str] = Field(
        None,
        min_length=2,
        max_length=100
    )

    last_name: Optional[str] = Field(
        None,
        min_length=2,
        max_length=100
    )

    email: Optional[EmailStr] = None

    phone: Optional[str] = Field(
        None,
        min_length=7,
        max_length=20
    )

    id_proof_type: Optional[str] = None
    id_proof_number: Optional[str] = None

    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None


# Guest Response
class GuestResponse(GuestBase):

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Testing Branch Compatibility
class GuestOut(BaseModel):

    id: int
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: str

    model_config = ConfigDict(from_attributes=True)
=======
from pydantic import BaseModel, EmailStr, ConfigDict, Field

class GuestCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    phone: str = Field(min_length=7, max_length=20)

class GuestUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=120)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, min_length=7, max_length=20)

class GuestOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    full_name: str
    email: str
    phone: str
>>>>>>> origin/yukta1
