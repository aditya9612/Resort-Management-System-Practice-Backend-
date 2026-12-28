from sqlalchemy.orm import Session

from app.models.user_role import UserRole


# Assign a role to a user
def create_user_role(
    db: Session,
    user_id: int,
    role_id: int,
) -> UserRole:

    new_user_role = UserRole(
        user_id=user_id,
        role_id=role_id,
    )

    db.add(new_user_role)
    db.commit()
    db.refresh(new_user_role)

    return new_user_role


# Get user-role assignment by ID
def get_user_role_by_id(
    db: Session,
    user_role_id: int,
) -> UserRole | None:

    return (
        db.query(UserRole)
        .filter(UserRole.id == user_role_id)
        .first()
    )


# Get all roles assigned to a user
def get_user_roles(
    db: Session,
    user_id: int,
) -> list[UserRole]:

    return (
        db.query(UserRole)
        .filter(UserRole.user_id == user_id)
        .all()
    )


# Get all users assigned to a role
def get_users_by_role(
    db: Session,
    role_id: int,
) -> list[UserRole]:

    return (
        db.query(UserRole)
        .filter(UserRole.role_id == role_id)
        .all()
    )


# Get all user-role assignments
def get_all_user_roles(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[UserRole]:

    return (
        db.query(UserRole)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Remove a role from a user
def delete_user_role(
    db: Session,
    user_role: UserRole,
) -> None:

    db.delete(user_role)
    db.commit()