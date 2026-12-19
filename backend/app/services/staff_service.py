from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.core.security import hash_password


def create_staff(db: Session, data):
    role = db.execute(
        text("SELECT id FROM roles WHERE id = :role_id AND id IN (2, 3)"),
        {"role_id": data.role_id}
    ).first()

    if not role:
        return False, "Role not found"

    existing = db.execute(
        text("SELECT id FROM users WHERE email = :email"),
        {"email": data.email}
    ).first()

    if existing:
        return False, "Email already exists"

    password_hash = hash_password(data.password)

    result = db.execute(
        text("""
            INSERT INTO users (role_id, full_name, email, password_hash)
            VALUES (:role_id, :full_name, :email, :password_hash)
            RETURNING id, full_name, email, role_id, is_active
        """),
        {
            "role_id": data.role_id,
            "full_name": data.full_name,
            "email": data.email,
            "password_hash": password_hash
        }
    ).mappings().first()

    db.commit()

    return True, dict(result)


def update_staff(db: Session, user_id: int, data):
    user = db.execute(
        text("""
    SELECT id FROM users
    WHERE id = :user_id AND role_id IN (2, 3)
"""),
        {"user_id": user_id}
    ).first()

    if not user:
        return False, "Staff account not found"

    if data.role_id is not None:
        role = db.execute(
            text("SELECT id FROM roles WHERE id = :role_id AND id IN (2, 3)"),
            {"role_id": data.role_id}
        ).first()

        if not role:
            return False, "Role not found"

    if data.email is not None:
        existing = db.execute(
            text("""
                SELECT id FROM users
                WHERE email = :email AND id != :user_id
            """),
            {"email": data.email, "user_id": user_id}
        ).first()

        if existing:
            return False, "Email already exists"

    db.execute(
        text("""
            UPDATE users
            SET full_name = COALESCE(:full_name, full_name),
                email = COALESCE(:email, email),
                role_id = COALESCE(:role_id, role_id),
                updated_at = NOW()
            WHERE id = :user_id
        """),
        {
            "full_name": data.full_name,
            "email": data.email,
            "role_id": data.role_id,
            "user_id": user_id
        }
    )

    db.commit()

    return True, "Staff account updated successfully"


def change_staff_status(db: Session, user_id: int, is_active: bool):
    user = db.execute(
        text("""
    SELECT id FROM users
    WHERE id = :user_id AND role_id IN (2, 3)
"""),
        {"user_id": user_id}
    ).first()

    if not user:
        return False, "Staff account not found"

    db.execute(
        text("""
            UPDATE users
            SET is_active = :is_active,
                updated_at = NOW()
            WHERE id = :user_id
        """),
        {
            "is_active": is_active,
            "user_id": user_id
        }
    )
    if not is_active:
        db.execute(
            text("""
                UPDATE sessions
                SET revoked_at = NOW()
                WHERE user_id = :user_id
                AND revoked_at IS NULL
            """),
            {"user_id": user_id}
        )
    
    db.commit()

    return True, "Staff account status updated successfully"