from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.otp import OTP
from app.utils.otp import generate_otp, get_otp_expiry, is_otp_expired
from app.services.email_service import send_otp_email
from datetime import datetime


def create_and_send_otp(db: Session, email: str) -> dict:
    """
    Generate OTP, store in database, and send via email
    
    Args:
        db: Database session
        email: User's email address
        
    Returns:
        Success message
    """
    
    # Check if OTP already exists for this email
    existing_otp = db.query(OTP).filter(OTP.email == email).first()
    
    if existing_otp:
        # Delete old OTP
        db.delete(existing_otp)
        db.commit()
    
    # Generate new OTP
    otp_code = generate_otp()
    expires_at = get_otp_expiry()
    
    # Store in database
    new_otp = OTP(
        email=email,
        otp_code=otp_code,
        expires_at=expires_at,
        is_used=False,
        attempts=0
    )
    
    db.add(new_otp)
    db.commit()
    db.refresh(new_otp)
    
    # Send email
    send_otp_email(email, otp_code)
    
    return {
        "message": "OTP sent successfully. Please check your email.",
        "email": email
    }


def verify_otp(db: Session, email: str, otp_code: str) -> bool:
    """
    Verify OTP code for given email
    
    Args:
        db: Database session
        email: User's email
        otp_code: OTP code to verify
        
    Returns:
        True if OTP is valid
        
    Raises:
        HTTPException if OTP is invalid/expired/used
    """
    
    # Get OTP from database
    otp_record = db.query(OTP).filter(OTP.email == email).first()
    
    if not otp_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No OTP found for this email. Please request a new one."
        )
    
    # Check if already used
    if otp_record.is_used:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This OTP has already been used. Please request a new one."
        )
    
    # Check if expired
    if is_otp_expired(otp_record.expires_at):
        db.delete(otp_record)
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="OTP has expired. Please request a new one."
        )
    
    # Check attempts (prevent brute force)
    if otp_record.attempts >= 5:
        db.delete(otp_record)
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many failed attempts. Please request a new OTP."
        )
    
    # Verify OTP code
    if otp_record.otp_code != otp_code:
        # Increment attempts
        otp_record.attempts += 1
        db.commit()
        
        remaining_attempts = 5 - otp_record.attempts
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid OTP code. {remaining_attempts} attempts remaining."
        )
    
    # OTP is valid - mark as used
    otp_record.is_used = True
    db.commit()
    
    return True
