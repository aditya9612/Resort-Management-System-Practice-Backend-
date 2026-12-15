
<<<<<<< HEAD
from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
=======
from pydantic import BaseModel, EmailStr


# Login Request Schema
class LoginSchema(BaseModel):
>>>>>>> origin/snehal
    email: EmailStr
    password: str


<<<<<<< HEAD
class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    is_active: bool

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
=======
# Login Response Schema
class LoginResponseSchema(BaseModel):
>>>>>>> origin/snehal
    access_token: str
    token_type: str = "bearer"
