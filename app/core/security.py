
from pwdlib import PasswordHash
from jose import jwt
from datetime import datetime, timedelta, timezone

from app.core.config import settings


password_hash = PasswordHash.recommended()


# Password Hashing
def hash_password(password: str) -> str:
    return password_hash.hash(password)


# Password Verification
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)


# JWT Access Token Generation
def create_access_token(data: dict) -> str:
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=30)

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return encoded_jwt


    # JWT Access Token Verification
def verify_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        return payload

    except Exception:
        return None
