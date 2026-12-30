
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class InvoiceItemBase(BaseModel):
    invoice_id: int = Field(gt=0)

    item_description: str = Field(
        min_length=1,
        max_length=255
    )

    item_type: str = Field(
        min_length=1,
        max_length=50
    )

    quantity: int = Field(default=1, gt=0)

    unit_price: Decimal = Field(ge=0)


class InvoiceItemCreate(InvoiceItemBase):
    pass


class InvoiceItemUpdate(BaseModel):
    item_description: str | None = Field(
        default=None,
        min_length=1,
        max_length=255
    )

    item_type: str | None = Field(
        default=None,
        min_length=1,
        max_length=50
    )

    quantity: int | None = Field(default=None, gt=0)

    unit_price: Decimal | None = Field(default=None, ge=0)


class InvoiceItemResponse(InvoiceItemBase):
    id: int
    total_price: Decimal
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
