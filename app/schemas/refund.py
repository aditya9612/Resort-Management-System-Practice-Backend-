from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator
class RefundCreate(BaseModel):
    payment_id: int
    booking_id: int
    amount: Decimal = Field(gt=0)
    refund_reason: str = Field(min_length=3)
    refund_method: str
    refund_status: str = "PENDING"
    @field_validator("refund_method")
    @classmethod
    def method_valid(cls, v):
        v=v.upper()
        if v not in {"CASH","CARD","UPI","BANK_TRANSFER"}: raise ValueError("Unsupported refund_method")
        return v
    @field_validator("refund_status")
    @classmethod
    def status_valid(cls, v):
        v=v.upper()
        if v not in {"PENDING","COMPLETED","FAILED"}: raise ValueError("Unsupported refund_status")
        return v
class RefundStatusUpdate(BaseModel):
    refund_status: str

    @field_validator("refund_status")
    @classmethod
    def status_valid(cls, v):
        v = v.upper()
        if v not in {"PENDING", "COMPLETED", "FAILED"}:
            raise ValueError("Refund status must be PENDING, COMPLETED or FAILED")
        return v

class RefundResponse(BaseModel):
    id: int
    refund_number: str
    payment_id: int
    booking_id: int
    amount: Decimal
    refund_reason: str
    refund_method: str
    refund_status: str
    processed_by: int | None
    processed_at: datetime | None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
