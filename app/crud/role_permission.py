from sqlalchemy.orm import Session

from app.models.role_permission import RolePermission


# Assign a permission to a role
def create_role_permission(
    db: Session,
    role_id: int,
    permission_id: int,
) -> RolePermission:

    new_role_permission = RolePermission(
        role_id=role_id,
        permission_id=permission_id,
    )

    db.add(new_role_permission)
    db.commit()
    db.refresh(new_role_permission)

    return new_role_permission


# Get role-permission assignment by ID
def get_role_permission_by_id(
    db: Session,
    role_permission_id: int,
) -> RolePermission | None:

    return (
        db.query(RolePermission)
        .filter(RolePermission.id == role_permission_id)
        .first()
    )


# Get all permissions assigned to a role
def get_role_permissions(
    db: Session,
    role_id: int,
) -> list[RolePermission]:

    return (
        db.query(RolePermission)
        .filter(RolePermission.role_id == role_id)
        .all()
    )


# Get all roles assigned to a permission
def get_roles_by_permission(
    db: Session,
    permission_id: int,
) -> list[RolePermission]:

    return (
        db.query(RolePermission)
        .filter(RolePermission.permission_id == permission_id)
        .all()
    )


# Get all role-permission assignments
def get_all_role_permissions(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[RolePermission]:

    return (
        db.query(RolePermission)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Remove a permission from a role
def delete_role_permission(
    db: Session,
    role_permission: RolePermission,
) -> None:

    db.delete(role_permission)
    db.commit()