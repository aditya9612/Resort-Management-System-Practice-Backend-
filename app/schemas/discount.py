from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, model_validator
class DiscountBase(BaseModel):
    discount_name: str = Field(min_length=1, max_length=100)
    discount_code: str = Field(min_length=2, max_length=50)
    description: str | None = None
    discount_type: str
    discount_value: Decimal = Field(gt=0)
    max_discount_amount: Decimal | None = Field(default=None, gt=0)
    min_booking_amount: Decimal = Field(default=Decimal("0.00"), ge=0)
    start_date: date
    end_date: date
    usage_limit: int | None = Field(default=None, gt=0)
    is_active: bool = True
    @model_validator(mode="after")
    def validate_discount(self):
        self.discount_type = self.discount_type.upper()
        if self.discount_type not in {"PERCENTAGE", "FIXED"}:
            raise ValueError("discount_type must be PERCENTAGE or FIXED")
        if self.discount_type == "PERCENTAGE" and self.discount_value > 100:
            raise ValueError("Percentage discount cannot exceed 100")
        if self.end_date < self.start_date:
            raise ValueError("end_date must be on or after start_date")
        return self
class DiscountCreate(DiscountBase): pass
class DiscountUpdate(BaseModel):
    discount_name: str | None = None
    description: str | None = None
    discount_value: Decimal | None = Field(default=None, gt=0)
    max_discount_amount: Decimal | None = Field(default=None, gt=0)
    min_booking_amount: Decimal | None = Field(default=None, ge=0)
    start_date: date | None = None
    end_date: date | None = None
    usage_limit: int | None = Field(default=None, gt=0)
    is_active: bool | None = None
class DiscountResponse(DiscountBase):
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
