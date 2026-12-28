
from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Schema for user login
class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128)


# Schema for returning authentication tokens
class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


# Schema for refreshing an access token
class RefreshTokenRequest(BaseModel):
    refresh_token: str = Field(..., min_length=1)


# Schema for authenticated user information
class AuthUserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    username: str
    is_active: bool
    is_superuser: bool

    model_config = ConfigDict(from_attributes=True)
