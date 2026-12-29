
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import department as department_crud
from app.schemas.department import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/departments",
    tags=["Departments"],
)


# Create a new department (Admin only)
@router.post(
    "/",
    response_model=DepartmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_department(
    department_data: DepartmentCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    existing_department = department_crud.get_department_by_name(
        db,
        department_data.name,
    )

    if existing_department:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Department already exists",
        )

    return department_crud.create_department(db, department_data)


# Get all departments (Admin only)
@router.get("/", response_model=list[DepartmentResponse])
def get_departments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return department_crud.get_departments(db, skip, limit)


# Get department by name (Admin only)
# Static route must be declared before dynamic ID route
@router.get("/by-name/{name}", response_model=DepartmentResponse)
def get_department_by_name(
    name: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    department = department_crud.get_department_by_name(db, name)

    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found",
        )

    return department


# Get department by ID (Admin only)
@router.get("/{department_id}", response_model=DepartmentResponse)
def get_department_by_id(
    department_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    department = department_crud.get_department_by_id(db, department_id)

    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found",
        )

    return department


# Update department (Admin only)
@router.put("/{department_id}", response_model=DepartmentResponse)
def update_department(
    department_id: int,
    department_data: DepartmentUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    department = department_crud.get_department_by_id(db, department_id)

    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found",
        )

    if department_data.name is not None:
        existing_department = department_crud.get_department_by_name(
            db,
            department_data.name,
        )

        if existing_department and existing_department.id != department_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Department name already exists",
            )

    return department_crud.update_department(
        db,
        department,
        department_data,
    )


# Delete department (Admin only)
@router.delete(
    "/{department_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    department = department_crud.get_department_by_id(db, department_id)

    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found",
        )

    department_crud.delete_department(db, department)

    return None
