
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class AmenityCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None


class AmenityUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    description: Optional[str] = None
    status: Optional[bool] = None


class AmenityResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    status: bool
    created_at: datetime

    model_config = {"from_attributes": True}
