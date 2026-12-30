
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud.dashboard import get_dashboard_summary
from app.core.dependencies import get_current_admin_user
from app.models.user import User


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/summary")
def dashboard_summary_api(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    return get_dashboard_summary(db)
