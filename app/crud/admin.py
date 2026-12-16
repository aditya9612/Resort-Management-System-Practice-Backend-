
from sqlalchemy.orm import Session

from app.models.user import User


def get_all_users(db: Session):
    return db.query(User).order_by(User.id).all()


def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(
        User.id == user_id
    ).first()


def update_user_status(db: Session, user_id: int, is_active: bool):
    user = get_user_by_id(db, user_id)

    if user is None:
        return None

    user.is_active = is_active
    db.commit()
    db.refresh(user)

    return user


def update_user_role(db: Session, user_id: int, is_admin: bool):
    user = get_user_by_id(db, user_id)

    if user is None:
        return None

    user.is_admin = is_admin
    db.commit()
    db.refresh(user)

    return user