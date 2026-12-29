
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Assign a permission to a role
class RolePermissionCreate(BaseModel):
    role_id: int = Field(..., gt=0)
    permission_id: int = Field(..., gt=0)


# Role-permission assignment response
class RolePermissionResponse(BaseModel):
    id: int
    role_id: int
    permission_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
