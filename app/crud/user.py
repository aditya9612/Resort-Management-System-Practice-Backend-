from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import get_password_hash


# Create a new user
def create_user(db: Session, user_data: UserCreate) -> User:

    hashed_password = get_password_hash(user_data.password)

    new_user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        username=user_data.username,
        hashed_password=hashed_password,
        phone=user_data.phone,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# Get user by ID
def get_user_by_id(db: Session, user_id: int) -> User | None:

    return db.query(User).filter(User.id == user_id).first()


# Get user by email
def get_user_by_email(db: Session, email: str) -> User | None:

    return db.query(User).filter(User.email == email).first()


# Get user by username
def get_user_by_username(db: Session, username: str) -> User | None:

    return db.query(User).filter(User.username == username).first()


# Get all users
def get_users(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[User]:

    return (
        db.query(User)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update user
def update_user(
    db: Session,
    user: User,
    user_data: UserUpdate,
) -> User:

    update_data = user_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)

    return user


# Delete user
def delete_user(db: Session, user: User) -> None:

    db.delete(user)
    db.commit()