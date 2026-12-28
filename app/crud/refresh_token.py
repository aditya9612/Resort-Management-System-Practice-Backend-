
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.refresh_token import RefreshToken


def create_refresh_token(
    db: Session,
    user_id: int,
    token_hash: str,
    expires_at: datetime,
    commit: bool = True,
):
    new_token = RefreshToken(
        user_id=user_id,
        token=token_hash,
        expires_at=expires_at,
        is_revoked=False,
    )

    db.add(new_token)

    if commit:
        db.commit()
        db.refresh(new_token)
    else:
        db.flush()

    return new_token


def revoke_refresh_token(
    db: Session,
    stored_token: RefreshToken,
    commit: bool = True,
):
    stored_token.is_revoked = True

    if commit:
        db.commit()
        db.refresh(stored_token)
    else:
        db.flush()

    return stored_token
