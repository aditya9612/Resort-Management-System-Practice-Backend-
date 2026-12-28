
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    model_validator,
)


BookingStatus = Literal[
    "PENDING",
    "CONFIRMED",
    "CHECKED_IN",
    "CHECKED_OUT",
    "CANCELLED",
]


class BookingCreate(BaseModel):
    guest_id: int = Field(gt=0)
    room_id: int = Field(gt=0)

    check_in_date: date
    check_out_date: date

    adults: int = Field(default=1, ge=1)
    children: int = Field(default=0, ge=0)

    price_per_night: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )

    tax_amount: Decimal = Field(
        default=Decimal("0.00"),
        ge=0,
        max_digits=12,
        decimal_places=2
    )

    special_requests: str | None = None

    @model_validator(mode="after")
    def validate_booking(self):
        if self.check_out_date <= self.check_in_date:
            raise ValueError(
                "Check-out date must be after check-in date"
            )

        return self

    @computed_field
    @property
    def number_of_nights(self) -> int:
        return (self.check_out_date - self.check_in_date).days

    @computed_field
    @property
    def subtotal(self) -> Decimal:
        return self.price_per_night * self.number_of_nights

    @computed_field
    @property
    def total_amount(self) -> Decimal:
        return self.subtotal + self.tax_amount


class BookingUpdate(BaseModel):
    room_id: int | None = Field(default=None, gt=0)

    check_in_date: date | None = None
    check_out_date: date | None = None

    adults: int | None = Field(default=None, ge=1)
    children: int | None = Field(default=None, ge=0)

    booking_status: BookingStatus | None = None
    special_requests: str | None = None

    @model_validator(mode="after")
    def validate_dates(self):
        if (
            self.check_in_date is not None
            and self.check_out_date is not None
            and self.check_out_date <= self.check_in_date
        ):
            raise ValueError(
                "Check-out date must be after check-in date"
            )

        return self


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

    created_by: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
