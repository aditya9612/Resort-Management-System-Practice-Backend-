
from datetime import date, datetime
from decimal import Decimal
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


# Allowed Booking Status
BookingStatus = Literal[
    "PENDING",
    "CONFIRMED",
    "CHECKED_IN",
    "CHECKED_OUT",
    "CANCELLED"
]


# BOOKING BASE SCHEMA
class BookingBase(BaseModel):

    booking_number: str = Field(
        ...,
        min_length=1,
        max_length=30
    )

    guest_id: int = Field(..., gt=0)

    room_id: int = Field(..., gt=0)

    check_in_date: date

    check_out_date: date

    adults: int = Field(default=1, ge=1)

    children: int = Field(default=0, ge=0)

    price_per_night: Decimal = Field(
        ...,
        gt=0,
        max_digits=10,
        decimal_places=2
    )

    special_requests: Optional[str] = None

    status: BookingStatus = "PENDING"

    booking_source: Optional[str] = Field(
        None,
        max_length=50
    )


# BOOKING CREATE SCHEMA
class BookingCreate(BookingBase):

    pass


# BOOKING UPDATE SCHEMA
class BookingUpdate(BaseModel):

    booking_number: Optional[str] = Field(
        None,
        min_length=1,
        max_length=30
    )

    guest_id: Optional[int] = Field(None, gt=0)

    room_id: Optional[int] = Field(None, gt=0)

    check_in_date: Optional[date] = None

    check_out_date: Optional[date] = None

    adults: Optional[int] = Field(None, ge=1)

    children: Optional[int] = Field(None, ge=0)

    price_per_night: Optional[Decimal] = Field(
        None,
        gt=0,
        max_digits=10,
        decimal_places=2
    )

    special_requests: Optional[str] = None

    status: Optional[BookingStatus] = None

    booking_source: Optional[str] = Field(
        None,
        max_length=50
    )


# BOOKING RESPONSE SCHEMA
class BookingResponse(BookingBase):

    total_nights: int

    total_amount: Decimal

    id: int

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
