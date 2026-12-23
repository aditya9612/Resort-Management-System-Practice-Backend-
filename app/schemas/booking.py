from datetime import date, datetime
from decimal import Decimal
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

BookingStatus = Literal['PENDING', 'PENDING_PAYMENT', 'CONFIRMED', 'CHECKED_IN', 'CHECKED_OUT', 'CANCELLED']

class BookingBase(BaseModel):
    booking_number: str = Field(..., min_length=1, max_length=30)
    guest_id: int = Field(..., gt=0)
    room_id: int = Field(..., gt=0)
    check_in_date: date
    check_out_date: date
    adults: int = Field(default=1, ge=1)
    children: int = Field(default=0, ge=0)
    number_of_guests: int = Field(default=1, ge=1)
    price_per_night: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    special_requests: Optional[str] = None
    status: BookingStatus = 'PENDING'
    booking_source: Optional[str] = Field(None, max_length=50)

    @model_validator(mode='after')
    def validate_dates(self):
        if self.check_out_date <= self.check_in_date:
            raise ValueError('check_out_date must be later than check_in_date')
        return self

class BookingCreate(BookingBase):
    pass

class BookingUpdate(BaseModel):
    booking_number: Optional[str] = Field(None, min_length=1, max_length=30)
    guest_id: Optional[int] = Field(None, gt=0)
    room_id: Optional[int] = Field(None, gt=0)
    check_in_date: Optional[date] = None
    check_out_date: Optional[date] = None
    adults: Optional[int] = Field(None, ge=1)
    children: Optional[int] = Field(None, ge=0)
    number_of_guests: Optional[int] = Field(None, ge=1)
    price_per_night: Optional[Decimal] = Field(None, gt=0, max_digits=10, decimal_places=2)
    special_requests: Optional[str] = None
    status: Optional[BookingStatus] = None
    booking_source: Optional[str] = Field(None, max_length=50)

class BookingResponse(BookingBase):
    total_nights: int
    total_amount: Decimal
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)

class BookingOut(BaseModel):
    id: int
    guest_id: int
    room_id: int
    check_in: date
    check_out: date
    number_of_guests: int
    total_amount: float
    status: str
    model_config = ConfigDict(from_attributes=True)
