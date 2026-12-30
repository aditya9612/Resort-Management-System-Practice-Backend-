from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
class BookingGuestCreate(BaseModel):
    booking_id: int
    guest_id: int
    guest_type: str = Field(default="ADULT", max_length=30)
class BookingGuestResponse(BaseModel):
    id: int
    booking_id: int
    guest_id: int
    guest_type: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
