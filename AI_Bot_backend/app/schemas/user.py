from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


# Base schema with common fields
class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr


# Schema for user registration (signup)
class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=100)


# Schema for user login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Schema for response (never send password!)
class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True  # Allows conversion from SQLAlchemy model


# Schema for JWT token response
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# Schema for token data (what's inside the JWT)
class TokenData(BaseModel):
    user_id: Optional[int] = None
