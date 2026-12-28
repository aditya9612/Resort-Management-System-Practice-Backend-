
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import user as user_crud
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


# Create a new user (Admin only)
@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    existing_email = user_crud.get_user_by_email(
        db,
        user_data.email,
    )

    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    existing_username = user_crud.get_user_by_username(
        db,
        user_data.username,
    )

    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already registered",
        )

    return user_crud.create_user(db, user_data)


# Get all users (Admin only)
@router.get(
    "/",
    response_model=list[UserResponse],
)
def get_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    return user_crud.get_users(db, skip, limit)


# Get user by email (Admin only)
# Static routes must be declared before dynamic ID routes
@router.get(
    "/by-email/{email}",
    response_model=UserResponse,
)
def get_user_by_email(
    email: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    user = user_crud.get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return user


# Get user by username (Admin only)
@router.get(
    "/by-username/{username}",
    response_model=UserResponse,
)
def get_user_by_username(
    username: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    user = user_crud.get_user_by_username(db, username)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return user


# Get user by ID (Admin only)
@router.get(
    "/{user_id}",
    response_model=UserResponse,
)
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    user = user_crud.get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return user


# Update user (Admin only)
@router.put(
    "/{user_id}",
    response_model=UserResponse,
)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    user = user_crud.get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return user_crud.update_user(db, user, user_data)


# Delete user (Admin only)
@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    user = user_crud.get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    user_crud.delete_user(db, user)

    return None
