from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from typing import Optional

# JWT Configuration
SECRET_KEY = "fe7894801f3b78eff453cc5ee6fb184d8326b1c023607bf9223e28e42da607a9"  # ← Replace with: openssl rand -hex 32
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token.
    
    Args:
        data: Dictionary containing user data (e.g., {"user_id": 1})
        expires_delta: Optional custom expiration time
        
    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()
    
    # Get current UTC time (timezone-aware)
    now_utc = datetime.now(timezone.utc)
    
    # Set expiration time
    if expires_delta:
        expire = now_utc + expires_delta
    else:
        expire = now_utc + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # Add expiration to token payload
    to_encode.update({"exp": expire})
    
    # Create JWT token
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_token(token: str) -> Optional[int]:
    """
    Decode and verify JWT token.
    
    Args:
        token: JWT token string
        
    Returns:
        User ID if token is valid, None otherwise
    """
    try:
        # Decode token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # Extract user_id from payload
        user_id: int = payload.get("user_id")
        
        if user_id is None:
            return None
            
        return user_id
        
    except JWTError:
        return None
