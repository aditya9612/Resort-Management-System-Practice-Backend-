
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class BookingDiscountCreate(BaseModel):
    booking_id: int = Field(gt=0)
    discount_id: int = Field(gt=0)


class BookingDiscountResponse(BaseModel):
    id: int
    booking_id: int
    discount_id: int
    discount_amount: Decimal
    applied_at: datetime

    model_config = ConfigDict(from_attributes=True)
