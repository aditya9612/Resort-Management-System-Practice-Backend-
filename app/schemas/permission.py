from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Schema for creating a new permission
class PermissionCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: str | None = None


# Schema for updating permission information
class PermissionUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = None


# Schema for returning permission information
class PermissionResponse(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)