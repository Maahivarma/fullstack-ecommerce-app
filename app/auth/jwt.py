"""
JWT token utilities
"""
from datetime import timedelta
from app.core.security import create_access_token, create_refresh_token
from app.core.config import settings


def generate_tokens(user_id: int, email: str) -> dict:
    """Generate access and refresh tokens for a user"""
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    access_token = create_access_token(
        data={"user_id": user_id, "email": email},
        expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(
        data={"user_id": user_id, "email": email}
    )
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }
