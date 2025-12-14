# app/routers/profile.py
from fastapi import APIRouter, Depends
from app.models.user import User
from app.schemas.user import UserResponse
from app.dependencies.auth import get_current_user  # ← Import from dependencies

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("/me", response_model=UserResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    """
    Get current user's profile.
    Requires valid JWT token in Authorization header.
    """
    return current_user
