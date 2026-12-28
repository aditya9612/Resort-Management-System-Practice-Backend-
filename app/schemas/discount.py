
from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class DiscountCreate(BaseModel):
    discount_name: str = Field(min_length=1, max_length=100)
    discount_code: str = Field(min_length=1, max_length=50)
    description: str | None = None

    discount_type: Literal["PERCENTAGE", "FIXED"]
    discount_value: Decimal = Field(gt=0, max_digits=12, decimal_places=2)

    max_discount_amount: Decimal | None = Field(default=None, gt=0)
    min_booking_amount: Decimal = Field(default=Decimal("0.00"), ge=0)

    start_date: date
    end_date: date

    usage_limit: int | None = Field(default=None, gt=0)
    is_active: bool = True

    @model_validator(mode="after")
    def validate_discount(self):
        if self.start_date >= self.end_date:
            raise ValueError("End date must be after start date")

        if self.discount_type == "PERCENTAGE" and self.discount_value > 100:
            raise ValueError("Percentage discount cannot exceed 100")

        return self


class DiscountUpdate(BaseModel):
    discount_name: str | None = Field(default=None, min_length=1, max_length=100)
    discount_code: str | None = Field(default=None, min_length=1, max_length=50)
    description: str | None = None

    discount_type: Literal["PERCENTAGE", "FIXED"] | None = None
    discount_value: Decimal | None = Field(
        default=None, gt=0, max_digits=12, decimal_places=2
    )

    max_discount_amount: Decimal | None = Field(default=None, gt=0)
    min_booking_amount: Decimal | None = Field(default=None, ge=0)

    start_date: date | None = None
    end_date: date | None = None

    usage_limit: int | None = Field(default=None, gt=0)
    is_active: bool | None = None


class DiscountResponse(BaseModel):
    id: int
    discount_name: str
    discount_code: str
    description: str | None
    discount_type: str
    discount_value: Decimal
    max_discount_amount: Decimal | None
    min_booking_amount: Decimal
    start_date: date
    end_date: date
    usage_limit: int | None
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
