import random
from datetime import datetime, timedelta


def generate_otp() -> str:
    """Generate a 6-digit OTP code"""
    return str(random.randint(100000, 999999))


def get_otp_expiry() -> datetime:
    """Get OTP expiry time (10 minutes from now)"""
    return datetime.now() + timedelta(minutes=2)


def is_otp_expired(expires_at: datetime) -> bool:
    """Check if OTP has expired"""
    return datetime.now() > expires_at
