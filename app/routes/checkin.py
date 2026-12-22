
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.checkin import CheckInCreate, CheckInResponse
from app.crud.checkin import create_checkin, get_checkins, get_checkin


router = APIRouter(
    prefix="/checkins",
    tags=["Check-ins"]
)


@router.post("/", response_model=CheckInResponse, status_code=201)
def create_checkin_api(
    data: CheckInCreate,
    db: Session = Depends(get_db)
):
    return create_checkin(db, data)


@router.get("/", response_model=list[CheckInResponse])
def get_checkins_api(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return get_checkins(db, skip, limit)


@router.get("/{checkin_id}", response_model=CheckInResponse)
def get_checkin_api(
    checkin_id: int,
    db: Session = Depends(get_db)
):
    checkin = get_checkin(db, checkin_id)

    if checkin is None:
        raise HTTPException(404, "Check-in not found")

    return checkin
