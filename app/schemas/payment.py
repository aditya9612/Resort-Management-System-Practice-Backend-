
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


PaymentMethod = Literal[
    "CASH",
    "CARD",
    "UPI",
    "BANK_TRANSFER"
]

PaymentStatus = Literal[
    "PENDING",
    "COMPLETED",
    "FAILED",
    "REFUNDED",
    "PARTIALLY_REFUNDED"
]


class PaymentCreate(BaseModel):
    booking_id: int = Field(gt=0)
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    payment_method: PaymentMethod
    received_by: int = Field(gt=0)
    transaction_reference: str | None = Field(default=None, max_length=150)
    payment_status: Literal["PENDING", "COMPLETED", "FAILED"] = "PENDING"
    payment_date: datetime | None = None
    notes: str | None = None


class PaymentUpdate(BaseModel):
    payment_method: PaymentMethod | None = None
    transaction_reference: str | None = Field(default=None, max_length=150)
    payment_status: PaymentStatus | None = None
    payment_date: datetime | None = None
    notes: str | None = None


class PaymentResponse(BaseModel):
    id: int
    payment_number: str
    booking_id: int
    amount: Decimal
    payment_method: str
    transaction_reference: str | None
    payment_status: str
    payment_date: datetime | None
    received_by: int
    notes: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
