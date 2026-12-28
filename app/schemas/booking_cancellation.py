
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


CancellationStatus = Literal[
    "REQUESTED",
    "APPROVED",
    "REJECTED",
    "COMPLETED"
]


class BookingCancellationCreate(BaseModel):
    booking_id: int = Field(gt=0)
    cancellation_reason: str = Field(min_length=1)
    cancelled_by: int = Field(gt=0)


class BookingCancellationResponse(BaseModel):
    id: int
    booking_id: int
    cancellation_reason: str
    cancelled_by: int
    cancellation_date: datetime
    cancellation_charge: Decimal
    refund_amount: Decimal
    cancellation_status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

