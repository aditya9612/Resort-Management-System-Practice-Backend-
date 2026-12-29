
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Schema for assigning a role to a user
class UserRoleCreate(BaseModel):
    user_id: int = Field(..., gt=0)
    role_id: int = Field(..., gt=0)


# Schema for returning user-role information
class UserRoleResponse(BaseModel):
    id: int
    user_id: int
    role_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
