
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class CheckoutBase(BaseModel):
    booking_id: int = Field(gt=0)
    checkin_id: int = Field(gt=0)
    actual_checkout_datetime: datetime
    extra_charges: Decimal = Field(default=Decimal("0.00"), ge=0)
    damage_charges: Decimal = Field(default=Decimal("0.00"), ge=0)
    notes: str | None = None


class CheckoutCreate(CheckoutBase):
    pass


class CheckoutUpdate(BaseModel):
    actual_checkout_datetime: datetime | None = None
    extra_charges: Decimal | None = Field(default=None, ge=0)
    damage_charges: Decimal | None = Field(default=None, ge=0)
    notes: str | None = None


class CheckoutResponse(CheckoutBase):
    id: int
    checkout_number: str
    checked_out_by: int
    total_additional_charges: Decimal
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
