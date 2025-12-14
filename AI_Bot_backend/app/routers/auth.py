from fastapi import APIRouter, Depends, Request, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
import os

from app.db.db import get_db
from app.schemas.user import UserCreate, UserLogin, Token
from app.services.auth_service import signup_user, login_user, google_login_user
from app.services.otp_service import verify_otp, create_and_send_otp
from app.models.user import User


# Pydantic models for OTP endpoints
class VerifyOTPRequest(BaseModel):
    email: str
    otp_code: str


class ResendOTPRequest(BaseModel):
    email: str


# Environment variables
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")


# Create router
router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/signup", status_code=201)
def signup_endpoint(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Register a new user and send OTP verification email.
    
    - **username**: User's display name
    - **email**: User's email (must be unique)
    - **password**: User's password (min 8 characters)
    
    Returns message to check email for OTP
    """
    return signup_user(db, user_data)


@router.post("/login", response_model=Token)
def login_endpoint(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):
    """
    Login with email and password.
    
    - **email**: User's email
    - **password**: User's password
    
    Returns JWT access token (only if email is verified)
    """
    return login_user(db, user_data)


@router.post("/google", response_model=Token)
async def google_login_endpoint(
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Login with Google OAuth.
    
    - **token**: Google ID token from frontend
    
    Returns JWT access token
    """
    body = await request.json()
    token = body.get("token")
    
    return google_login_user(db, token, GOOGLE_CLIENT_ID)


@router.post("/verify-otp")
def verify_otp_endpoint(
    request: VerifyOTPRequest,
    db: Session = Depends(get_db)
):
    """
    Verify OTP code and activate user account.
    
    - **email**: User's email address
    - **otp_code**: 6-digit OTP code received via email
    
    Returns success message if OTP is valid
    """
    try:
        # Verify OTP
        verify_otp(db, request.email, request.otp_code)
        
        # Update user's is_verified status
        user = db.query(User).filter(User.email == request.email).first()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        user.is_verified = True
        db.commit()
        
        return {
            "message": "Email verified successfully! You can now login.",
            "email": request.email
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.post("/resend-otp")
def resend_otp_endpoint(
    request: ResendOTPRequest,
    db: Session = Depends(get_db)
):
    """
    Resend OTP code to user's email.
    
    - **email**: User's email address
    
    Returns success message
    """
    try:
        # Check if user exists
        user = db.query(User).filter(User.email == request.email).first()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        if user.is_verified:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already verified. Please login."
            )
        
        # Resend OTP
        result = create_and_send_otp(db, request.email)
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
