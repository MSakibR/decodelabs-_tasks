from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


# Base Schema
class UserBase(BaseModel):
    name: str
    email: EmailStr


# Create User Request Schema
class UserCreate(UserBase):
    password: str


# Update User Request Schema
class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None


# Response Schema
class UserResponse(UserBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
