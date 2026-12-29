
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.role import Role
from app.models.permission import Permission
from app.models.role_permission import RolePermission
from app.schemas.role_permission import (
    RolePermissionCreate,
    RolePermissionResponse,
)
from app.crud import role_permission as role_permission_crud
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/role-permissions",
    tags=["Role Permissions"],
)


# Assign a permission to a role (Admin only)
@router.post(
    "/",
    response_model=RolePermissionResponse,
    status_code=status.HTTP_201_CREATED,
)
def assign_permission_to_role(
    assignment_data: RolePermissionCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    role = db.query(Role).filter(
        Role.id == assignment_data.role_id
    ).first()

    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )

    permission = db.query(Permission).filter(
        Permission.id == assignment_data.permission_id
    ).first()

    if not permission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Permission not found",
        )

    existing_assignment = (
        db.query(RolePermission)
        .filter(
            RolePermission.role_id == assignment_data.role_id,
            RolePermission.permission_id == assignment_data.permission_id,
        )
        .first()
    )

    if existing_assignment:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Permission is already assigned to this role",
        )

    return role_permission_crud.create_role_permission(
        db=db,
        role_id=assignment_data.role_id,
        permission_id=assignment_data.permission_id,
    )


# Get all role-permission assignments (Admin only)
@router.get(
    "/",
    response_model=list[RolePermissionResponse],
)
def get_all_role_permissions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return role_permission_crud.get_all_role_permissions(
        db=db,
        skip=skip,
        limit=limit,
    )


# Get all permissions assigned to a role (Admin only)
# Static routes must be declared before dynamic ID route
@router.get(
    "/by-role/{role_id}",
    response_model=list[RolePermissionResponse],
)
def get_permissions_by_role(
    role_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    role = db.query(Role).filter(
        Role.id == role_id
    ).first()

    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )

    return role_permission_crud.get_role_permissions(
        db=db,
        role_id=role_id,
    )


# Get all roles assigned to a permission (Admin only)
@router.get(
    "/by-permission/{permission_id}",
    response_model=list[RolePermissionResponse],
)
def get_roles_by_permission(
    permission_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    permission = (
        db.query(Permission)
        .filter(Permission.id == permission_id)
        .first()
    )

    if not permission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Permission not found",
        )

    return role_permission_crud.get_roles_by_permission(
        db=db,
        permission_id=permission_id,
    )


# Get role-permission assignment by ID (Admin only)
@router.get(
    "/{role_permission_id}",
    response_model=RolePermissionResponse,
)
def get_role_permission(
    role_permission_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    assignment = role_permission_crud.get_role_permission_by_id(
        db=db,
        role_permission_id=role_permission_id,
    )

    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role-permission assignment not found",
        )

    return assignment


# Remove a permission from a role (Admin only)
@router.delete(
    "/{role_permission_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_permission_from_role(
    role_permission_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    assignment = role_permission_crud.get_role_permission_by_id(
        db=db,
        role_permission_id=role_permission_id,
    )

    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role-permission assignment not found",
        )

    role_permission_crud.delete_role_permission(
        db=db,
        role_permission=assignment,
    )

    return None
