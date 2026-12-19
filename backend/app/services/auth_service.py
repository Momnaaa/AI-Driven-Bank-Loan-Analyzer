
import hashlib
from datetime import datetime, timedelta, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.core.security import (
    verify_password,
    create_access_token
)


def login_user(db: Session, email: str, password: str):
    result = db.execute(
        text("""
            SELECT id, role_id, full_name, email, password_hash,
                   is_active, failed_login_attempts, locked_until
            FROM users
            WHERE email = :email
        """),
        {"email": email}
    ).mappings().first()

    if not result:
        return None, "Invalid email or password"

    if not result["is_active"]:
        return None, "Account is inactive"

    now = datetime.now(timezone.utc)
    locked_until = result["locked_until"]
    attempts = result["failed_login_attempts"]

    if locked_until and locked_until > now:
        return None, "Account is temporarily locked"

    if locked_until and locked_until <= now:
        attempts = 0

        db.execute(
            text("""
                UPDATE users
                SET failed_login_attempts = 0,
                    locked_until = NULL
                WHERE id = :user_id
            """),
            {"user_id": result["id"]}
        )

    if not verify_password(password, result["password_hash"]):
        attempts += 1

        if attempts >= 5:
            db.execute(
                text("""
                    UPDATE users
                    SET failed_login_attempts = 5,
                        locked_until = :locked_until
                    WHERE id = :user_id
                """),
                {
                    "locked_until": now + timedelta(minutes=15),
                    "user_id": result["id"]
                }
            )
        else:
            db.execute(
                text("""
                    UPDATE users
                    SET failed_login_attempts = :attempts
                    WHERE id = :user_id
                """),
                {
                    "attempts": attempts,
                    "user_id": result["id"]
                }
            )

        db.commit()
        return None, "Invalid email or password"

    db.execute(
        text("""
            UPDATE users
            SET failed_login_attempts = 0,
                locked_until = NULL
            WHERE id = :user_id
        """),
        {"user_id": result["id"]}
    )

    token = create_access_token(result["id"])
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    db.execute(
        text("""
            INSERT INTO sessions (user_id, token_hash, expires_at)
            VALUES (:user_id, :token_hash, :expires_at)
        """),
        {
            "user_id": result["id"],
            "token_hash": token_hash,
            "expires_at": now + timedelta(minutes=30)
        }
    )

    db.commit()

    return {
        "access_token": token,
        "token_type": "bearer"
    }, None
