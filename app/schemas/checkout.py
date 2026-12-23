
from datetime import datetime
from decimal import Decimal
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field


PaymentStatus = Literal[
    "PENDING",
    "PAID",
    "PARTIAL"
]


class CheckOutCreate(BaseModel):

    booking_id: int = Field(..., gt=0)

    food_charges: Decimal = Field(default=0, ge=0)

    service_charges: Decimal = Field(default=0, ge=0)

    extra_charges: Decimal = Field(default=0, ge=0)

    discount: Decimal = Field(default=0, ge=0)

    tax_amount: Decimal = Field(default=0, ge=0)

    payment_status: PaymentStatus = "PENDING"

    notes: Optional[str] = None

    checked_out_by: Optional[str] = None


class CheckOutResponse(BaseModel):

    id: int
    booking_id: int
    guest_id: int
    room_id: int

    actual_checkout_time: datetime

    room_charges: Decimal
    food_charges: Decimal
    service_charges: Decimal
    extra_charges: Decimal

    discount: Decimal
    tax_amount: Decimal
    final_amount: Decimal

    payment_status: str

    notes: Optional[str] = None
    checked_out_by: Optional[str] = None

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
