
from pydantic import BaseModel, EmailStr


# Login Request Schema
class LoginSchema(BaseModel):
    email: EmailStr
    password: str


# Login Response Schema
class LoginResponseSchema(BaseModel):
    access_token: str
    token_type: str = "bearer"
