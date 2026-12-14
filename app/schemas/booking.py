from datetime import date
from pydantic import BaseModel, ConfigDict, Field, model_validator


class BookingCreate(BaseModel):
    guest_id: int = Field(gt=0)
    room_id: int = Field(gt=0)
    check_in: date
    check_out: date
    number_of_guests: int = Field(default=1, ge=1)

    @model_validator(mode="after")
    def validate_dates(self):
        if self.check_out <= self.check_in:
            raise ValueError("check_out must be later than check_in")
        return self


class BookingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int | None
    guest_id: int
    room_id: int
    check_in: date
    check_out: date
    number_of_guests: int
    total_amount: float
    status: str
