
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CheckinBase(BaseModel):
    booking_id: int = Field(gt=0)
    guest_id: int = Field(gt=0)
    room_id: int = Field(gt=0)
    actual_checkin_datetime: datetime
    id_proof_verified: bool = False
    number_of_guests: int = Field(gt=0)
    notes: str | None = None


class CheckinCreate(CheckinBase):
    pass


class CheckinUpdate(BaseModel):
    actual_checkin_datetime: datetime | None = None
    id_proof_verified: bool | None = None
    number_of_guests: int | None = Field(default=None, gt=0)
    notes: str | None = None


class CheckinResponse(CheckinBase):
    id: int
    checkin_number: str
    checked_in_by: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
