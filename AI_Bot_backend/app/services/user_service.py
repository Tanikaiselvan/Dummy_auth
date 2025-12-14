from sqlalchemy.orm import Session
from app.models.user import User
from typing import Optional


def create_user(db: Session, username: str, email: str, hashed_password: str) -> User:
    """
    Create a new user in database.
    
    Args:
        db: Database session
        username: User's username
        email: User's email
        hashed_password: Already hashed password
        
    Returns:
        Created User object
    """
    new_user = User(
        username=username,
        email=email,
        hashed_password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    """
    Get user by ID.
    
    Args:
        db: Database session
        user_id: User's ID
        
    Returns:
        User object if found, None otherwise
    """
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """
    Get user by username.
    
    Args:
        db: Database session
        username: User's username
        
    Returns:
        User object if found, None otherwise
    """
    return db.query(User).filter(User.username == username).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """
    Get user by email.
    
    Args:
        db: Database session
        email: User's email
        
    Returns:
        User object if found, None otherwise
    """
    return db.query(User).filter(User.email == email).first()


def update_user(db: Session, user_id: int, update_data: dict) -> Optional[User]:
    """
    Update user details.
    
    Args:
        db: Database session
        user_id: User's ID
        update_data: Dictionary with fields to update
        
    Returns:
        Updated User object if found, None otherwise
    """
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        return None
    
    for key, value in update_data.items():
        setattr(user, key, value)
    
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> bool:
    """
    Delete user from database.
    
    Args:
        db: Database session
        user_id: User's ID
        
    Returns:
        True if deleted, False if user not found
    """
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        return False
    
    db.delete(user)
    db.commit()
    return True
