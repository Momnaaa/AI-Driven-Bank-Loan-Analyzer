from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.db.session import get_db
from backend.app.schemas.auth import LoginRequest, LoginResponse
from backend.app.services.auth_service import login_user

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    result, error = login_user(db, data.email, data.password)

    if error:
        raise HTTPException(
            status_code=401,
            detail=error
        )

    return result