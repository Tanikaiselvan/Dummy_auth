# app/dependencies/auth.py
"""
Authentication dependencies for FastAPI routes.
These are used with Depends() to inject authenticated user into endpoints.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.db.db import get_db
from app.models.user import User
from app.utils.jwt import decode_token

# HTTPBearer automatically extracts "Authorization: Bearer <token>" header
security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
) -> User:
    """
    FastAPI dependency to get the current authenticated user.
    
    How it works:
    1. Extracts JWT token from Authorization header (via HTTPBearer)
    2. Decodes token to get user_id (via decode_token)
    3. Queries database for user
    4. Validates user exists and is active
    5. Returns User object
    
    Usage in routes:
        @router.get("/protected")
        def protected_route(current_user: User = Depends(get_current_user)):
            return {"user": current_user.username}
    
    Raises:
        HTTPException 401: Invalid/expired token or user not found
        HTTPException 403: User account is disabled
    """
    # Extract token from Authorization header
    token = credentials.credentials
    
    # Decode token to get user_id
    user_id = decode_token(token)
    
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Query user from database
    user = db.query(User).filter(User.id == user_id).first()
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Check if account is active
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is disabled. Please contact support.",
        )
    
    return user
