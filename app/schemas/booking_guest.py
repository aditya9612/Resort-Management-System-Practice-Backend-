
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class BookingGuestCreate(BaseModel):
    booking_id: int = Field(gt=0)
    guest_id: int = Field(gt=0)
    guest_type: Literal["ADULT", "CHILD"] = "ADULT"


class BookingGuestResponse(BaseModel):
    id: int
    booking_id: int
    guest_id: int
    guest_type: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

