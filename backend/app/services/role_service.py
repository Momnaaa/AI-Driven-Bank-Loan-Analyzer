from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all_roles(db: Session):
    result = db.execute(
        text("""
            SELECT id, name, description
            FROM roles
            ORDER BY id
        """)
    ).mappings().all()

    return [dict(role) for role in result]


def get_all_permissions(db: Session):
    result = db.execute(
        text("""
            SELECT id, name, code, description
            FROM permissions
            ORDER BY id
        """)
    ).mappings().all()

    return [dict(permission) for permission in result]


def get_user_permissions(db: Session, user_id: int):
    result = db.execute(
        text("""
            SELECT p.id, p.name, p.code, p.description
            FROM permissions p
            JOIN role_permissions rp
                ON p.id = rp.permission_id
            JOIN users u
                ON u.role_id = rp.role_id
            WHERE u.id = :user_id
            ORDER BY p.id
        """),
        {"user_id": user_id}
    ).mappings().all()

    return [dict(permission) for permission in result]


def has_permission(db: Session, user_id: int, permission_code: str):
    result = db.execute(
        text("""
            SELECT EXISTS (
                SELECT 1
                FROM users u
                JOIN role_permissions rp
                    ON u.role_id = rp.role_id
                JOIN permissions p
                    ON rp.permission_id = p.id
                WHERE u.id = :user_id
                  AND u.is_active = TRUE
                  AND p.code = :permission_code
            )
        """),
        {
            "user_id": user_id,
            "permission_code": permission_code
        }
    ).scalar()

    return result


def assign_role(db: Session, user_id: int, role_id: int):
    user = db.execute(
        text("""
            SELECT id
            FROM users
            WHERE id = :user_id
        """),
        {"user_id": user_id}
    ).first()

    if not user:
        return False, "User not found"

    role = db.execute(
        text("""
            SELECT id
            FROM roles
            WHERE id = :role_id
        """),
        {"role_id": role_id}
    ).first()

    if not role:
        return False, "Role not found"

    db.execute(
        text("""
            UPDATE users
            SET role_id = :role_id,
                updated_at = NOW()
            WHERE id = :user_id
        """),
        {
            "role_id": role_id,
            "user_id": user_id
        }
    )

    db.commit()

    return True, "Role assigned successfully"