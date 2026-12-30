from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, model_validator

class BookingCreate(BaseModel):
    guest_id: int
    room_id: int
    check_in_date: date
    check_out_date: date
    adults: int = Field(default=1, ge=1)
    children: int = Field(default=0, ge=0)
    price_per_night: Decimal | None = Field(default=None, gt=0)
    tax_amount: Decimal = Field(default=Decimal("0.00"), ge=0)
    discount_code: str | None = Field(default=None, max_length=50)
    additional_guest_ids: list[int] = Field(default_factory=list)
    special_requests: str | None = None
    @model_validator(mode="after")
    def dates_valid(self):
        if self.check_out_date <= self.check_in_date:
            raise ValueError("check_out_date must be after check_in_date")
        if len(set(self.additional_guest_ids)) != len(self.additional_guest_ids):
            raise ValueError("additional_guest_ids must not contain duplicates")
        if self.guest_id in self.additional_guest_ids:
            raise ValueError("Primary guest must not be repeated as an additional guest")
        return self

class BookingUpdate(BaseModel):
    check_in_date: date | None = None
    check_out_date: date | None = None
    adults: int | None = Field(default=None, ge=1)
    children: int | None = Field(default=None, ge=0)
    special_requests: str | None = None

class BookingStatusUpdate(BaseModel):
    new_status: str = Field(min_length=2, max_length=30)
    remarks: str | None = None

class BookingResponse(BaseModel):
    id: int
    booking_number: str
    guest_id: int
    room_id: int
    booking_date: datetime
    check_in_date: date
    check_out_date: date
    adults: int
    children: int
    number_of_nights: int
    price_per_night: Decimal
    subtotal: Decimal
    discount_amount: Decimal
    tax_amount: Decimal
    total_amount: Decimal
    booking_status: str
    special_requests: str | None
    created_by: int | None
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)

class AvailabilityRequest(BaseModel):
    room_id: int
    check_in_date: date
    check_out_date: date
    @model_validator(mode="after")
    def dates_valid(self):
        if self.check_out_date <= self.check_in_date:
            raise ValueError("check_out_date must be after check_in_date")
        return self

class AvailabilityResponse(BaseModel):
    room_id: int
    available: bool
    conflicting_booking_ids: list[int] = Field(default_factory=list)
