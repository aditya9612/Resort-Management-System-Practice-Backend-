
from sqlalchemy.orm import Session

from app.models.permission import Permission
from app.schemas.permission import PermissionCreate, PermissionUpdate


# Create a new permission
def create_permission(
    db: Session,
    permission: PermissionCreate,
) -> Permission:

    db_permission = Permission(
        name=permission.name,
        description=permission.description,
    )

    db.add(db_permission)
    db.commit()
    db.refresh(db_permission)

    return db_permission


# Get permission by ID
def get_permission_by_id(
    db: Session,
    permission_id: int,
) -> Permission | None:

    return (
        db.query(Permission)
        .filter(Permission.id == permission_id)
        .first()
    )


# Get permission by name
def get_permission_by_name(
    db: Session,
    name: str,
) -> Permission | None:

    return (
        db.query(Permission)
        .filter(Permission.name == name)
        .first()
    )


# Get all permissions
def get_permissions(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Permission]:

    return (
        db.query(Permission)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update permission
def update_permission(
    db: Session,
    db_permission: Permission,
    permission_data: PermissionUpdate,
) -> Permission:

    update_data = permission_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(db_permission, field, value)

    db.commit()
    db.refresh(db_permission)

    return db_permission


# Delete permission
def delete_permission(
    db: Session,
    db_permission: Permission,
) -> None:

    db.delete(db_permission)
    db.commit()
