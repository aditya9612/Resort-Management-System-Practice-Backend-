
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.depends import get_db
from app.curd import admin
from app.schemas.admin import AdminCreateSchema, AdminResponseSchema


router = APIRouter(
    prefix="/admin",
    tags=["Admin Registration"]
)


@router.post(
    "/register",
    response_model=AdminResponseSchema,
    status_code=status.HTTP_201_CREATED
)
def register_admin(
    admin_data: AdminCreateSchema,
    db: Session = Depends(get_db)
):
    db_admin = admin.create_admin(db, admin_data)

    if db_admin is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    return db_admin
