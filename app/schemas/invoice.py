
from datetime import date, datetime
from decimal import Decimal
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field


PaymentStatus = Literal[
    "PENDING",
    "PAID",
    "PARTIAL",
    "OVERDUE",
    "CANCELLED"
]


class InvoiceCreate(BaseModel):

    invoice_number: str = Field(..., min_length=1, max_length=30)

    checkout_id: int = Field(..., gt=0)

    issue_date: date

    due_date: Optional[date] = None

    discount: Decimal = Field(default=0, ge=0)

    tax_amount: Decimal = Field(default=0, ge=0)

    payment_status: PaymentStatus = "PENDING"

    payment_method: Optional[str] = None

    notes: Optional[str] = None


class InvoiceUpdate(BaseModel):

    due_date: Optional[date] = None

    discount: Optional[Decimal] = Field(default=None, ge=0)

    tax_amount: Optional[Decimal] = Field(default=None, ge=0)

    payment_status: Optional[PaymentStatus] = None

    payment_method: Optional[str] = None

    notes: Optional[str] = None


class InvoiceResponse(BaseModel):

    id: int
    invoice_number: str

    checkout_id: int
    booking_id: int
    guest_id: int

    issue_date: date
    due_date: Optional[date]

    subtotal: Decimal
    discount: Decimal
    tax_amount: Decimal
    total_amount: Decimal

    payment_status: str
    payment_method: Optional[str]
    notes: Optional[str]

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
