from pydantic import BaseModel, ConfigDict, Field

class PaymentCreate(BaseModel):
    booking_id: int = Field(gt=0)
    method: str = Field(default="MANUAL", max_length=30)
    transaction_reference: str | None = Field(default=None, max_length=100)

class PaymentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    booking_id: int
    amount: float
    method: str
    status: str
    transaction_reference: str | None
