
import hashlib
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from sqlalchemy import text

from backend.app.db.session import get_db
from backend.app.schemas.auth import LoginRequest, LoginResponse
from backend.app.services.auth_service import login_user
from backend.app.core.dependencies import get_current_user, security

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


@router.post("/logout")
def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    result = db.execute(
        text("""
            UPDATE sessions
            SET revoked_at = :revoked_at
            WHERE token_hash = :token_hash
              AND user_id = :user_id
              AND revoked_at IS NULL
        """),
        {
            "revoked_at": datetime.now(timezone.utc),
            "token_hash": token_hash,
            "user_id": user_id
        }
    )

    db.commit()

    if result.rowcount == 0:
        raise HTTPException(
            status_code=401,
            detail="Session is already invalid"
        )

    return {
        "message": "Logout successful"
    }
