from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Schema for creating an amenity
class AmenityCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str | None = None


# Schema for updating an amenity
class AmenityUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = None
    is_active: bool | None = None


# Schema for returning amenity information
class AmenityResponse(BaseModel):
    id: int
    name: str
    description: str | None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)