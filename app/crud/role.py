from sqlalchemy.orm import Session

from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate


# Create a new role
def create_role(db: Session, role_data: RoleCreate) -> Role:

    new_role = Role(
        name=role_data.name,
        description=role_data.description,
    )

    db.add(new_role)
    db.commit()
    db.refresh(new_role)

    return new_role


# Get role by ID
def get_role_by_id(db: Session, role_id: int) -> Role | None:

    return db.query(Role).filter(Role.id == role_id).first()


# Get role by name
def get_role_by_name(db: Session, name: str) -> Role | None:

    return db.query(Role).filter(Role.name == name).first()


# Get all roles
def get_roles(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Role]:

    return (
        db.query(Role)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update role
def update_role(
    db: Session,
    role: Role,
    role_data: RoleUpdate,
) -> Role:

    update_data = role_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(role, field, value)

    db.commit()
    db.refresh(role)

    return role


# Delete role
def delete_role(db: Session, role: Role) -> None:

    db.delete(role)
    db.commit()