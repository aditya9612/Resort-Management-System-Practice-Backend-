
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import role as role_crud
from app.schemas.role import RoleCreate, RoleUpdate, RoleResponse
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/roles",
    tags=["Roles"],
)


# Create a new role (Admin only)
@router.post(
    "/",
    response_model=RoleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_role(
    role_data: RoleCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    existing_role = role_crud.get_role_by_name(
        db,
        role_data.name,
    )

    if existing_role:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Role already exists",
        )

    return role_crud.create_role(db, role_data)


# Get all roles (Admin only)
@router.get(
    "/",
    response_model=list[RoleResponse],
)
def get_roles(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    return role_crud.get_roles(db, skip, limit)


# Get role by name (Admin only)
# Static route must be declared before dynamic ID route
@router.get(
    "/by-name/{name}",
    response_model=RoleResponse,
)
def get_role_by_name(
    name: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    role = role_crud.get_role_by_name(db, name)

    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )

    return role


# Get role by ID (Admin only)
@router.get(
    "/{role_id}",
    response_model=RoleResponse,
)
def get_role_by_id(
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

    return role


# Update role (Admin only)
@router.put(
    "/{role_id}",
    response_model=RoleResponse,
)
def update_role(
    role_id: int,
    role_data: RoleUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):

    role = role_crud.get_role_by_id(db, role_id)

    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )

    return role_crud.update_role(db, role, role_data)


# Delete role (Admin only)
@router.delete(
    "/{role_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_role(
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

    role_crud.delete_role(db, role)

    return None
