
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


RefundStatus = Literal[
    "PENDING",
    "COMPLETED",
    "FAILED"
]

RefundMethod = Literal[
    "CASH",
    "CARD",
    "UPI",
    "BANK_TRANSFER"
]


class RefundCreate(BaseModel):
    payment_id: int = Field(gt=0)
    booking_id: int = Field(gt=0)
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    refund_reason: str = Field(min_length=1)
    processed_by: int = Field(gt=0)
    refund_method: RefundMethod | None = None


class RefundUpdate(BaseModel):
    refund_status: RefundStatus | None = None
    refund_method: RefundMethod | None = None
    processed_at: datetime | None = None


class RefundResponse(BaseModel):
    id: int
    refund_number: str
    payment_id: int
    booking_id: int
    amount: Decimal
    refund_reason: str
    refund_method: str | None
    refund_status: str
    processed_by: int
    processed_at: datetime | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
