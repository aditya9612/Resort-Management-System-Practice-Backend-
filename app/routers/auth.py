
import hashlib
from datetime import datetime, timezone

import jwt
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.connection import get_db
from app.models.user import User
from app.models.refresh_token import RefreshToken

from app.schemas.user import UserCreate, UserResponse
from app.schemas.auth import (
    UserLogin,
    TokenResponse,
    RefreshTokenRequest,
    AuthUserResponse,
)

from app.crud.user import (
    create_user,
    get_user_by_email,
    get_user_by_username,
)

from app.crud.refresh_token import (
    create_refresh_token,
    revoke_refresh_token,
)

from app.core.security import (
    verify_password,
    create_access_token,
    create_refresh_token as generate_refresh_token,
    decode_token,
)

from app.core.dependencies import get_current_active_user


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


# Generate SHA-256 hash of refresh token
def hash_refresh_token(token: str) -> str:
    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()


# Register a new user
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db),
):

    if get_user_by_email(db, user_data.email):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    if get_user_by_username(db, user_data.username):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already registered",
        )

    try:
        return create_user(db, user_data)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email or username already registered",
        )


# Login user
@router.post(
    "/login",
    response_model=TokenResponse,
)
def login_user(
    login_data: UserLogin,
    db: Session = Depends(get_db),
):

    user = get_user_by_email(db, login_data.email)

    if user is None or not verify_password(
        login_data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user",
        )

    token_data = {
        "sub": str(user.id),
    }

    access_token = create_access_token(token_data)

    refresh_token = generate_refresh_token(token_data)

    payload = decode_token(refresh_token)

    expires_at = datetime.fromtimestamp(
        payload["exp"],
        tz=timezone.utc,
    ).replace(tzinfo=None)

    token_hash = hash_refresh_token(refresh_token)

    create_refresh_token(
        db=db,
        user_id=user.id,
        token_hash=token_hash,
        expires_at=expires_at,
    )

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
    )


# Refresh access and refresh tokens
@router.post(
    "/refresh",
    response_model=TokenResponse,
)
def refresh_access_token(
    request_data: RefreshTokenRequest,
    db: Session = Depends(get_db),
):

    raw_token = request_data.refresh_token

    try:
        payload = decode_token(raw_token)

        if payload.get("type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token",
            )

        user_id = int(payload.get("sub"))

    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token",
        )

    token_hash = hash_refresh_token(raw_token)

    try:
        # Lock the refresh token row to prevent concurrent reuse
        stored_token = (
            db.query(RefreshToken)
            .filter(RefreshToken.token == token_hash)
            .with_for_update()
            .first()
        )

        if (
            stored_token is None
            or stored_token.is_revoked
            or stored_token.user_id != user_id
            or stored_token.expires_at
            <= datetime.now(timezone.utc).replace(tzinfo=None)
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token is invalid or revoked",
            )

        user = db.query(User).filter(
            User.id == user_id
        ).first()

        if user is None or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found or inactive",
            )

        token_data = {
            "sub": str(user.id),
        }

        new_access_token = create_access_token(token_data)

        new_refresh_token = generate_refresh_token(token_data)

        new_payload = decode_token(new_refresh_token)

        new_expires_at = datetime.fromtimestamp(
            new_payload["exp"],
            tz=timezone.utc,
        ).replace(tzinfo=None)

        new_token_hash = hash_refresh_token(new_refresh_token)

        # Revoke old token without committing
        revoke_refresh_token(
            db,
            stored_token,
            commit=False,
        )

        # Store new token without committing
        create_refresh_token(
            db=db,
            user_id=user.id,
            token_hash=new_token_hash,
            expires_at=new_expires_at,
            commit=False,
        )

        # Commit both operations atomically
        db.commit()

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise

    return TokenResponse(
        access_token=new_access_token,
        refresh_token=new_refresh_token,
        token_type="bearer",
    )


# Logout user by revoking refresh token
@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
)
def logout_user(
    request_data: RefreshTokenRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):

    try:
        payload = decode_token(request_data.refresh_token)

        if payload.get("type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token",
            )

        token_user_id = int(payload.get("sub"))

    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
        )

    if token_user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Refresh token does not belong to current user",
        )

    token_hash = hash_refresh_token(
        request_data.refresh_token
    )

    stored_token = (
        db.query(RefreshToken)
        .filter(RefreshToken.token == token_hash)
        .with_for_update()
        .first()
    )

    if (
        stored_token is None
        or stored_token.is_revoked
        or stored_token.user_id != current_user.id
        or stored_token.expires_at
        <= datetime.now(timezone.utc).replace(tzinfo=None)
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token is invalid or already revoked",
        )

    revoke_refresh_token(db, stored_token)

    return None


# Get current authenticated user
@router.get(
    "/me",
    response_model=AuthUserResponse,
)
def get_my_profile(
    current_user: User = Depends(get_current_active_user),
):

    return current_user
