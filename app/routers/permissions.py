
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import permission as permission_crud
from app.schemas.permission import (
    PermissionCreate,
    PermissionUpdate,
    PermissionResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/permissions",
    tags=["Permissions"],
)


# Create a new permission (Admin only)
@router.post(
    "/",
    response_model=PermissionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_permission(
    permission_data: PermissionCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    existing_permission = permission_crud.get_permission_by_name(
        db,
        permission_data.name,
    )

    if existing_permission:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Permission already exists",
        )

    return permission_crud.create_permission(db, permission_data)


# Get all permissions (Admin only)
@router.get("/", response_model=list[PermissionResponse])
def get_permissions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return permission_crud.get_permissions(db, skip, limit)


# Get permission by name (Admin only)
# Static route must be declared before dynamic ID route
@router.get("/by-name/{name}", response_model=PermissionResponse)
def get_permission_by_name(
    name: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    permission = permission_crud.get_permission_by_name(db, name)

    if not permission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Permission not found",
        )

    return permission


# Get permission by ID (Admin only)
@router.get("/{permission_id}", response_model=PermissionResponse)
def get_permission_by_id(
    permission_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    permission = permission_crud.get_permission_by_id(db, permission_id)

    if not permission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Permission not found",
        )

    return permission


# Update permission (Admin only)
@router.put("/{permission_id}", response_model=PermissionResponse)
def update_permission(
    permission_id: int,
    permission_data: PermissionUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    permission = permission_crud.get_permission_by_id(db, permission_id)

    if not permission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Permission not found",
        )

    if permission_data.name is not None:
        existing_permission = permission_crud.get_permission_by_name(
            db,
            permission_data.name,
        )

        if existing_permission and existing_permission.id != permission_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Permission name already exists",
            )

    return permission_crud.update_permission(
        db,
        permission,
        permission_data,
    )


# Delete permission (Admin only)
@router.delete(
    "/{permission_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_permission(
    permission_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    permission = permission_crud.get_permission_by_id(db, permission_id)

    if not permission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Permission not found",
        )

    permission_crud.delete_permission(db, permission)

    return None
