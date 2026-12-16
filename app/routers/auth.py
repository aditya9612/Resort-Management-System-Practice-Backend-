from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import (
    create_access_token as create_v1_access_token,
    hash_password,
    verify_password,
)
from app.core.database import get_db as get_core_db
from app.core.depends import get_current_admin, get_db
from app.core.security import create_access_token
from app.crud.auth import authenticate_user
from app.models.user import User
from app.schemas.auth import (
    LoginResponseSchema,
    LoginSchema,
    TokenResponse,
    UserRegister,
    UserResponse,
)

router = APIRouter()

v1_router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"],
)

auth_router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


# User Registration
@v1_router.post("/register", response_model=UserResponse, status_code=201)
def register_user(
    payload: UserRegister,
    db: Session = Depends(get_core_db),
):
    existing_user = db.scalar(
        select(User).where(User.email == payload.email)
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered",
        )

    new_user = User(
        full_name=payload.full_name,
        email=payload.email,
        hashed_password=hash_password(payload.password),
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# User Login (OAuth2 form)
@v1_router.post("/login", response_model=TokenResponse)
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_core_db),
):
    user = db.scalar(
        select(User).where(User.email == form_data.username)
    )

    if not user or not verify_password(
        form_data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="User account is inactive",
        )

    token = create_v1_access_token({
        "sub": str(user.id),
    })

    return {
        "access_token": token,
        "token_type": "bearer",
    }


# User Login (JSON payload)
@auth_router.post("/login", response_model=LoginResponseSchema)
def login(
    login_data: LoginSchema,
    db: Session = Depends(get_db),
):
    user = authenticate_user(
        db,
        login_data.email,
        login_data.password,
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }


# Admin Dashboard
@auth_router.get("/admin/dashboard")
def admin_dashboard(
    current_user: User = Depends(get_current_admin),
):
    return {
        "message": "Welcome to Admin Dashboard",
        "admin_name": current_user.full_name,
        "role": current_user.role,
    }


router.include_router(v1_router)
router.include_router(auth_router)
