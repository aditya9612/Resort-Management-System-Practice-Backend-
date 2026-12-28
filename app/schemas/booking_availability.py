
from datetime import date
from pydantic import BaseModel, Field, model_validator


class BookingAvailabilityRequest(BaseModel):
    check_in_date: date
    check_out_date: date

    @model_validator(mode="after")
    def validate_dates(self):
        if self.check_out_date <= self.check_in_date:
            raise ValueError("Check-out date must be after check-in date.")
        return self


class RoomAvailabilityResponse(BaseModel):
    room_id: int
    room_number: str
    status: str
    is_available: bool
    message: str