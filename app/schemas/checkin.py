
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class CheckInCreate(BaseModel):

    booking_id: int = Field(..., gt=0)

    id_proof_type: Optional[str] = None

    id_proof_number: Optional[str] = None

    number_of_guests: int = Field(default=1, ge=1)

    notes: Optional[str] = None

    checked_in_by: Optional[str] = None


class CheckInResponse(BaseModel):

    id: int
    booking_id: int
    guest_id: int
    room_id: int

    actual_checkin_time: datetime

    id_proof_type: Optional[str] = None
    id_proof_number: Optional[str] = None

    number_of_guests: int

    notes: Optional[str] = None
    checked_in_by: Optional[str] = None

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

