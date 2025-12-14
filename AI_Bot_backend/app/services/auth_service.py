from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.services.user_service import create_user, get_user_by_username, get_user_by_email
from app.utils.hashing import hash_password, verify_password
from app.utils.jwt import create_access_token
from app.schemas.user import UserCreate, UserLogin
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests
from app.models.user import User
from app.services.otp_service import create_and_send_otp


def signup_user(db: Session, user_data: UserCreate) -> dict:
    """
    Handle user registration logic with OTP verification.
    Creates user with is_verified=FALSE and sends OTP.
    """
    
    # Check if email already exists
    existing_email = get_user_by_email(db, user_data.email)
    if existing_email:
        # If user exists but not verified, allow resending OTP
        if not existing_email.is_verified:
            # Delete old user and create new (or just resend OTP)
            create_and_send_otp(db, user_data.email)
            return {
                "message": "Account exists but not verified. OTP sent to your email.",
                "email": user_data.email,
                "requires_verification": True
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered and verified. Please login."
            )
    
    # Hash the password
    hashed_password = hash_password(user_data.password)
    
    # Create user with is_verified=FALSE
    new_user = create_user(
        db=db,
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password
    )
    
    # Generate and send OTP
    otp_response = create_and_send_otp(db, new_user.email)
    
    return {
        "message": "Signup successful! Please check your email for verification code.",
        "email": new_user.email,
        "requires_verification": True
    }

def login_user(db: Session, user_data: UserLogin) -> dict:
    """
    Handle user login logic.
    
    Args:
        db: Database session
        user_data: User login data (username, password)
        
    Returns:
        Dictionary with access_token
        
    Raises:
        HTTPException: If credentials are invalid
    """
    
    # Get user from database by username
    user = get_user_by_email(db, user_data.email) 
    
    # Check if user exists
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    # Verify password
    if not verify_password(user_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    # Check if user account is active
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is disabled"
        )
    # Check if user account is verified
    if not user.is_verified:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Please verify your email before logging in"
        )
    # Generate JWT token
    access_token = create_access_token(data={"user_id": user.id})
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


def google_login_user(db: Session, token: str, google_client_id: str) -> dict:
    """
    Handle Google OAuth login logic.
    
    Args:
        db: Database session
        token: Google ID token from frontend
        google_client_id: Google OAuth Client ID
        
    Returns:
        Dictionary with access_token and user info
        
    Raises:
        HTTPException: If token is invalid or verification fails
    """
    
    if not token:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Token is required"
        )
    
    try:
        # Verify the Google ID token
        idinfo = id_token.verify_oauth2_token(
            token, 
            google_requests.Request(), 
            google_client_id,
            clock_skew_in_seconds=10
        )
        
        # Verify the issuer
        if idinfo['iss'] not in ['accounts.google.com', 'https://accounts.google.com']:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid token issuer"
            )
        
        # Get user info from Google token
        email = idinfo.get('email')
        name = idinfo.get('name', '')
        google_id = idinfo.get('sub')
        
        if not email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email not found in token"
            )
        
        # Check if user exists in database
        user = get_user_by_email(db, email)
        
        if not user:
            # Create new user if doesn't exist
            # Use email prefix as username
            username = name

            # Create user directly (Google users don't need password)
            user = User(
                email=email,
                username=username,
                hashed_password="",  # No password for Google users
                google_id=google_id,
                is_active=True,
                is_verified=True
            )
            db.add(user)
            db.commit()
            db.refresh(user)
        else:
            # Update google_id if user exists but didn't have it
            if not user.google_id:
                user.google_id = google_id
                db.commit()
                db.refresh(user)
        
        # Generate JWT token
        access_token = create_access_token(data={"user_id": user.id})
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "email": user.email,
                "username": user.username,
                "is_active": user.is_active
            }
        }
        
    except ValueError as e:
        # Token verification failed
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid token: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Google login failed: {str(e)}"
        )
