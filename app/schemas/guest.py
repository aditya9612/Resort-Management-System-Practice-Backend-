
from datetime import datetime, date

from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Literal


class GuestCreate(BaseModel):
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)

    email: EmailStr | None = None
    phone: str = Field(min_length=10, max_length=20)

    gender: Literal["MALE", "FEMALE", "OTHER"] | None = None
    date_of_birth: date | None = None

    address: str | None = None
    city: str | None = Field(default=None, max_length=100)
    state: str | None = Field(default=None, max_length=100)
    country: str | None = Field(default=None, max_length=100)

    id_proof_type: str | None = Field(default=None, max_length=50)
    id_proof_number: str | None = Field(default=None, max_length=100)


class GuestUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=1, max_length=100)
    last_name: str | None = Field(default=None, min_length=1, max_length=100)

    email: EmailStr | None = None
    phone: str | None = Field(default=None, min_length=10, max_length=20)

    gender: Literal["MALE", "FEMALE", "OTHER"] | None = None
    date_of_birth: date | None = None

    address: str | None = None
    city: str | None = Field(default=None, max_length=100)
    state: str | None = Field(default=None, max_length=100)
    country: str | None = Field(default=None, max_length=100)

    id_proof_type: str | None = Field(default=None, max_length=50)
    id_proof_number: str | None = Field(default=None, max_length=100)


class GuestResponse(BaseModel):
    id: int

    first_name: str
    last_name: str

    email: EmailStr | None
    phone: str

    gender: str | None
    date_of_birth: date | None

    address: str | None
    city: str | None
    state: str | None
    country: str | None

    id_proof_type: str | None
    id_proof_number: str | None

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
