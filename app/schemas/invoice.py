
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class InvoiceBase(BaseModel):
    booking_id: int = Field(gt=0)
    guest_id: int = Field(gt=0)

    subtotal: Decimal = Field(ge=0)
    discount_amount: Decimal = Field(default=Decimal("0.00"), ge=0)
    tax_amount: Decimal = Field(default=Decimal("0.00"), ge=0)
    additional_charges: Decimal = Field(default=Decimal("0.00"), ge=0)

    paid_amount: Decimal = Field(default=Decimal("0.00"), ge=0)

    issue_date: date
    due_date: date | None = None
    notes: str | None = None


class InvoiceCreate(InvoiceBase):
    pass


class InvoiceUpdate(BaseModel):
    discount_amount: Decimal | None = Field(default=None, ge=0)
    tax_amount: Decimal | None = Field(default=None, ge=0)
    additional_charges: Decimal | None = Field(default=None, ge=0)
    paid_amount: Decimal | None = Field(default=None, ge=0)
    due_date: date | None = None
    notes: str | None = None


class InvoiceResponse(InvoiceBase):
    id: int
    invoice_number: str
    grand_total: Decimal
    balance_amount: Decimal
    invoice_status: str
    generated_by: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
