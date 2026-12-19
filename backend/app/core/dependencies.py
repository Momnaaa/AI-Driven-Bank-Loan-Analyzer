
import hashlib

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.db.session import get_db
from backend.app.core.security import decode_access_token
from backend.app.services.role_service import has_permission

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    try:
        payload = decode_access_token(token)
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    session = db.execute(
        text("""
            SELECT user_id
            FROM sessions
            WHERE token_hash = :token_hash
              AND revoked_at IS NULL
              AND expires_at > NOW()
        """),
        {"token_hash": token_hash}
    ).mappings().first()

    if not session or session["user_id"] != user_id:
        raise HTTPException(
            status_code=401,
            detail="Token is invalid or has been revoked",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user_id
def require_permission(permission_code: str):
    def permission_checker(
        user_id: int = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        if not has_permission(db, user_id, permission_code):
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to perform this action"
            )

        return user_id

    return permission_checker
