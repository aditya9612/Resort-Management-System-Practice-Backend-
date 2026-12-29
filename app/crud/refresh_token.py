
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.refresh_token import RefreshToken


# Create a new refresh token hash
def create_refresh_token(
    db: Session,
    user_id: int,
    token_hash: str,
    expires_at: datetime,
    commit: bool = True,
) -> RefreshToken:

    new_refresh_token = RefreshToken(
        user_id=user_id,
        token=token_hash,
        expires_at=expires_at,
    )

    db.add(new_refresh_token)

    if commit:
        db.commit()
        db.refresh(new_refresh_token)
    else:
        db.flush()

    return new_refresh_token


# Get refresh token record by ID
def get_refresh_token_by_id(
    db: Session,
    token_id: int,
) -> RefreshToken | None:

    return (
        db.query(RefreshToken)
        .filter(RefreshToken.id == token_id)
        .first()
    )


# Get refresh token record by its SHA-256 hash
def get_refresh_token(
    db: Session,
    token_hash: str,
) -> RefreshToken | None:

    return (
        db.query(RefreshToken)
        .filter(RefreshToken.token == token_hash)
        .first()
    )


# Get all refresh tokens belonging to a user
def get_user_refresh_tokens(
    db: Session,
    user_id: int,
) -> list[RefreshToken]:

    return (
        db.query(RefreshToken)
        .filter(RefreshToken.user_id == user_id)
        .all()
    )


# Get all refresh tokens
def get_all_refresh_tokens(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[RefreshToken]:

    return (
        db.query(RefreshToken)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Revoke a refresh token
def revoke_refresh_token(
    db: Session,
    refresh_token: RefreshToken,
    commit: bool = True,
) -> RefreshToken:

    refresh_token.is_revoked = True

    if commit:
        db.commit()
        db.refresh(refresh_token)

    return refresh_token


# Delete a refresh token
def delete_refresh_token(
    db: Session,
    refresh_token: RefreshToken,
) -> None:

    db.delete(refresh_token)
    db.commit()
