
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.depends import get_current_admin
from app.crud.admin import (
    get_all_users,
    get_user_by_id,
    update_user_status,
    update_user_role,
)
from app.models.user import User


router = APIRouter(
    prefix="/admin",
    tags=["Admin Dashboard"]
)


@router.get("/dashboard")
def admin_dashboard(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return {
        "message": "Welcome to Admin Dashboard",
        "admin": current_admin.full_name,
        "total_users": db.query(User).count(),
    }


@router.get("/users")
def list_users(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return get_all_users(db)


@router.get("/users/{user_id}")
def user_details(
    user_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    user = get_user_by_id(db, user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user


@router.patch("/users/{user_id}/status")
def change_user_status(
    user_id: int,
    is_active: bool,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    user = update_user_status(db, user_id, is_active)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return {"message": "User status updated", "is_active": user.is_active}


@router.patch("/users/{user_id}/role")
def change_user_role(
    user_id: int,
    is_admin: bool,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    user = update_user_role(db, user_id, is_admin)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return {"message": "User role updated", "is_admin": user.is_admin}
