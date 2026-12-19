from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.db.session import get_db
from backend.app.schemas.roles import (
    AssignRoleRequest,
    RoleResponse,
    PermissionResponse
)
from backend.app.core.dependencies import (
    get_current_user,
    require_permission
)
from backend.app.services.role_service import (
    get_all_roles,
    get_all_permissions,
    get_user_permissions,
    assign_role
)

router = APIRouter(prefix="/api/roles", tags=["Roles and Permissions"])


@router.get("/", response_model=list[RoleResponse])
def list_roles(
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_all_roles(db)


@router.get("/permissions", response_model=list[PermissionResponse])
def list_permissions(
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_all_permissions(db)


@router.get("/my-permissions", response_model=list[PermissionResponse])
def my_permissions(
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_user_permissions(db, user_id)


@router.post("/assign")
def role_assignment(
    data: AssignRoleRequest,
    current_user: int = Depends(require_permission("manage_roles")),
    db: Session = Depends(get_db)
):
    if data.user_id == current_user:
        raise HTTPException(
            status_code=400,
            detail="You cannot change your own role"
        )

    success, message = assign_role(
        db,
        data.user_id,
        data.role_id
    )

    if not success:
        raise HTTPException(
            status_code=404,
            detail=message
        )

    return {"message": message}