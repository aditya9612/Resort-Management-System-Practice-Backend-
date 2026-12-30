from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_active_user
from app.database.connection import get_db
from app.models.staff import Staff

ALLOWED_ROLE_NAMES = {"admin", "manager", "receptionist", "front desk", "front_desk", "accountant", "staff"}

def get_current_resort_staff(
    current_user=Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    role_names = {a.role.name.strip().lower() for a in current_user.user_roles if a.role}
    linked_staff = db.query(Staff).filter(Staff.user_id == current_user.id).first()
    if current_user.is_superuser or linked_staff is not None or role_names.intersection(ALLOWED_ROLE_NAMES):
        return current_user
    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Authorized resort staff access required")
