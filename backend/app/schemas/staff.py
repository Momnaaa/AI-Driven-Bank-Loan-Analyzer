from pydantic import BaseModel, EmailStr, Field


class StaffCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)
    role_id: int = Field(gt=0)


class StaffUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None
    role_id: int | None = Field(default=None, gt=0)


class StaffResponse(BaseModel):
    id: int
    full_name: str
    email: str
    role_id: int
    is_active: bool