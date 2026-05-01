from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


from modules.users.models.user_models import UserRole

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class CreateUserRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    
    role: UserRole = UserRole.USER
    bio: Optional[str] = None




class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: UserRole
    bio: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None    

    class Config:
        from_attributes = True


