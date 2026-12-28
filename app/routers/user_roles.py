
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import user_role as user_role_crud
from app.crud import user as user_crud
from app.crud import role as role_crud
from app.schemas.user_role import (
    UserRoleCreate,
    UserRoleResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/user-roles",
    tags=["User Roles"],
)


# Assign a role to a user (Admin only)
@router.post(
    "/",
    response_model=UserRoleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user_role(
    assignment_data: UserRoleCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    # Check whether user exists
    user = user_crud.get_user_by_id(
        db,
        assignment_data.user_id,
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    # Check whether role exists
    role = role_crud.get_role_by_id(
        db,
        assignment_data.role_id,
    )

    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )

    # Check duplicate role assignment
    existing_roles = user_role_crud.get_user_roles(
        db,
        assignment_data.user_id,
    )

    for assignment in existing_roles:
        if assignment.role_id == assignment_data.role_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="This role is already assigned to this user",
            )

    return user_role_crud.create_user_role(
        db,
        assignment_data.user_id,
        assignment_data.role_id,
    )


# Get all user-role assignments (Admin only)
@router.get("/", response_model=list[UserRoleResponse])
def get_all_user_roles(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return user_role_crud.get_all_user_roles(
        db,
        skip,
        limit,
    )


# Get all roles assigned to a user (Admin only)
# Static routes must be declared before dynamic ID route
@router.get("/by-user/{user_id}", response_model=list[UserRoleResponse])
def get_user_roles(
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

    return user_role_crud.get_user_roles(db, user_id)


# Get all users assigned to a role (Admin only)
@router.get("/by-role/{role_id}", response_model=list[UserRoleResponse])
def get_users_by_role(
    role_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    role = role_crud.get_role_by_id(db, role_id)

    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )

    return user_role_crud.get_users_by_role(db, role_id)


# Get user-role assignment by ID (Admin only)
@router.get("/{user_role_id}", response_model=UserRoleResponse)
def get_user_role_by_id(
    user_role_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    assignment = user_role_crud.get_user_role_by_id(
        db,
        user_role_id,
    )

    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User role assignment not found",
        )

    return assignment


# Remove a role from a user (Admin only)
@router.delete(
    "/{user_role_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_user_role(
    user_role_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    assignment = user_role_crud.get_user_role_by_id(
        db,
        user_role_id,
    )

    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User role assignment not found",
        )

    user_role_crud.delete_user_role(db, assignment)

    return None
