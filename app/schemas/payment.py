from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator
class PaymentCreate(BaseModel):
    booking_id: int
    amount: Decimal = Field(gt=0)
    payment_method: str
    transaction_reference: str | None = Field(default=None, max_length=150)
    payment_status: str = "PENDING"
    notes: str | None = None
    @field_validator("payment_method")
    @classmethod
    def method_valid(cls, v):
        v=v.upper()
        if v not in {"CASH","CARD","UPI","BANK_TRANSFER"}: raise ValueError("Unsupported payment_method")
        return v
    @field_validator("payment_status")
    @classmethod
    def status_valid(cls, v):
        v=v.upper()
        if v not in {"PENDING","COMPLETED","FAILED"}: raise ValueError("New payments may be PENDING, COMPLETED or FAILED")
        return v
class PaymentStatusUpdate(BaseModel):
    payment_status: str

    @field_validator("payment_status")
    @classmethod
    def status_valid(cls, v):
        v = v.upper()
        if v not in {"PENDING", "COMPLETED", "FAILED"}:
            raise ValueError("Payment status must be PENDING, COMPLETED or FAILED")
        return v

class PaymentResponse(BaseModel):
    id: int
    payment_number: str
    booking_id: int
    amount: Decimal
    payment_method: str
    transaction_reference: str | None
    payment_status: str
    payment_date: datetime | None
    received_by: int | None
    notes: str | None
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
