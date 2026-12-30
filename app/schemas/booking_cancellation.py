from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
class BookingCancellationCreate(BaseModel):
    cancellation_reason: str = Field(min_length=3)
    cancellation_charge: Decimal = Field(default=Decimal("0.00"), ge=0)
class BookingCancellationResponse(BaseModel):
    id: int
    booking_id: int
    cancellation_reason: str
    cancelled_by: int | None
    cancellation_date: datetime
    cancellation_charge: Decimal
    refund_amount: Decimal
    cancellation_status: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
