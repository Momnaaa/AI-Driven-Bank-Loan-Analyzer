from pydantic import BaseModel, Field


class AssignRoleRequest(BaseModel):
    user_id: int = Field(gt=0)
    role_id: int = Field(gt=0)


class RoleResponse(BaseModel):
    id: int
    name: str
    description: str | None = None


class PermissionResponse(BaseModel):
    id: int
    name: str
    code: str
    description: str | None = None