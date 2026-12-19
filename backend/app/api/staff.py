from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.db.session import get_db
from backend.app.core.dependencies import require_permission
from backend.app.schemas.staff import StaffCreate, StaffUpdate, StaffResponse
from backend.app.services.staff_service import (
    create_staff,
    update_staff,
    change_staff_status
)

router = APIRouter(prefix="/api/staff", tags=["Staff Management"])


@router.post("/", response_model=StaffResponse, status_code=201)
def add_staff(
    data: StaffCreate,
    current_user: int = Depends(require_permission("manage_staff")),
    db: Session = Depends(get_db)
):
    success, result = create_staff(db, data)

    if not success:
        raise HTTPException(status_code=400, detail=result)

    return result


@router.put("/{user_id}")
def edit_staff(
    user_id: int,
    data: StaffUpdate,
    current_user: int = Depends(require_permission("manage_staff")),
    db: Session = Depends(get_db)
):
    success, result = update_staff(db, user_id, data)

    if not success:
        status_code = 404 if result == "Staff account not found" else 400
        raise HTTPException(status_code=status_code, detail=result)

    return {"message": result}


@router.patch("/{user_id}/activate")
def activate_staff(
    user_id: int,
    current_user: int = Depends(require_permission("manage_staff")),
    db: Session = Depends(get_db)
):
    success, result = change_staff_status(db, user_id, True)

    if not success:
        raise HTTPException(status_code=404, detail=result)

    return {"message": "Staff account activated successfully"}


@router.patch("/{user_id}/deactivate")
def deactivate_staff(
    user_id: int,
    current_user: int = Depends(require_permission("manage_staff")),
    db: Session = Depends(get_db)
):
    success, result = change_staff_status(db, user_id, False)

    if not success:
        raise HTTPException(status_code=404, detail=result)

    return {"message": "Staff account deactivated successfully"}