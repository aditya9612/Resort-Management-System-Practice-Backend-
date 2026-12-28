from sqlalchemy.orm import Session

from app.models.department import Department
from app.schemas.department import DepartmentCreate, DepartmentUpdate


# Create a new department
def create_department(
    db: Session,
    department_data: DepartmentCreate,
) -> Department:

    new_department = Department(
        name=department_data.name,
        description=department_data.description,
    )

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return new_department


# Get department by ID
def get_department_by_id(
    db: Session,
    department_id: int,
) -> Department | None:

    return (
        db.query(Department)
        .filter(Department.id == department_id)
        .first()
    )


# Get department by name
def get_department_by_name(
    db: Session,
    name: str,
) -> Department | None:

    return (
        db.query(Department)
        .filter(Department.name == name)
        .first()
    )


# Get all departments
def get_departments(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Department]:

    return (
        db.query(Department)
        .offset(skip)
        .limit(limit)
        .all()
    )


# Update department
def update_department(
    db: Session,
    department: Department,
    department_data: DepartmentUpdate,
) -> Department:

    update_data = department_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(department, field, value)

    db.commit()
    db.refresh(department)

    return department


# Delete department
def delete_department(
    db: Session,
    department: Department,
) -> None:

    db.delete(department)
    db.commit()