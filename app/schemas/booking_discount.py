from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict
class BookingDiscountResponse(BaseModel):
    id: int
    booking_id: int
    discount_id: int
    discount_amount: Decimal
    applied_at: datetime
    model_config = ConfigDict(from_attributes=True)
