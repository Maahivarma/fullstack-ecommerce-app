"""
Authentication routes - Complete JWT authentication system
"""
from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.schemas.user import UserCreate, UserLogin, UserResponse, UserUpdate
from app.schemas.auth import Token, TokenRefresh, PasswordChange
from app.services.user_service import UserService
from app.auth.jwt import generate_tokens
from app.auth.dependencies import get_current_user, get_current_active_user, get_current_admin_user
from app.models.user import User
from app.core.security import decode_token, verify_password, get_password_hash
from app.core.docs import REQUEST_EXAMPLES, RESPONSE_EXAMPLES

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
    responses={
        401: {"description": "Unauthorized - Invalid or missing authentication token"},
        403: {"description": "Forbidden - Insufficient permissions"},
        422: {"description": "Validation error - Invalid input data"}
    }
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="""
    Create a new user account.
    
    **Features:**
    - Email must be unique
    - Password is automatically hashed
    - Default role is "user" (can be set to "admin")
    - Returns user information without password
    
    **Validation:**
    - Email must be valid email format
    - Password minimum 8 characters
    - Name is required
    """,
    responses={
        201: {
            "description": "User created successfully",
            "content": {
                "application/json": {
                    "example": RESPONSE_EXAMPLES["user_response"]
                }
            }
        },
        400: {"description": "Email already registered or validation error"}
    }
)
def register(
    user_data: UserCreate = Body(..., example=REQUEST_EXAMPLES["user_create"]),
    db: Session = Depends(get_db)
):
    """
    Register a new user.
    
    - **name**: User's full name
    - **email**: User's email address (must be unique)
    - **password**: User's password (minimum 8 characters)
    - **role**: User role (default: user, optional: admin)
    """
    user = UserService.create_user(db, user_data)
    return user


@router.post(
    "/login",
    response_model=Token,
    summary="Login and get JWT tokens",
    description="""
    Authenticate user and receive access and refresh tokens.
    
    **Returns:**
    - Access token (short-lived, 30 minutes)
    - Refresh token (long-lived, 7 days)
    - Token type (bearer)
    
    **Usage:**
    Include the access token in the Authorization header for protected routes.
    """,
    responses={
        200: {
            "description": "Login successful",
            "content": {
                "application/json": {
                    "example": RESPONSE_EXAMPLES["token_response"]
                }
            }
        },
        401: {"description": "Invalid email or password"}
    }
)
def login(
    credentials: UserLogin = Body(..., example=REQUEST_EXAMPLES["user_login"]),
    db: Session = Depends(get_db)
):
    """
    Login with email and password.
    
    Returns:
    - **access_token**: JWT access token (short-lived)
    - **refresh_token**: JWT refresh token (long-lived)
    - **token_type**: Token type (bearer)
    
    Use the access_token in the Authorization header for protected routes:
    ```
    Authorization: Bearer <access_token>
    ```
    """
    user = UserService.authenticate_user(db, credentials.email, credentials.password)
    tokens = generate_tokens(user.id, user.email)
    return tokens


@router.post(
    "/refresh",
    response_model=Token,
    summary="Refresh access token",
    description="Exchange refresh token for a new access token."
)
def refresh_token(token_data: TokenRefresh, db: Session = Depends(get_db)):
    """
    Refresh access token using refresh token.
    
    - **refresh_token**: Valid refresh token
    
    Returns new access and refresh tokens.
    """
    # Decode and validate refresh token
    payload = decode_token(token_data.refresh_token, token_type="refresh")
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Get user_id from token
    user_id = payload.get("user_id") or payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload"
        )
    
    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid user ID in token"
        )
    
    # Verify user exists and is active
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )
    
    # Generate new tokens
    tokens = generate_tokens(user.id, user.email)
    return tokens


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user information",
    description="Get information about the currently authenticated user."
)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Get current authenticated user information.
    
    Requires valid JWT access token in Authorization header.
    """
    return current_user


@router.put(
    "/me",
    response_model=UserResponse,
    summary="Update current user profile",
    description="Update current user's profile information."
)
def update_current_user_profile(
    user_data: UserUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Update current user's profile.
    
    All fields are optional. Only provided fields will be updated.
    """
    updated_user = UserService.update_user(db, current_user.id, user_data)
    return updated_user


@router.post(
    "/change-password",
    status_code=status.HTTP_200_OK,
    summary="Change password",
    description="Change current user's password."
)
def change_password(
    password_data: PasswordChange,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Change user password.
    
    - **current_password**: Current password for verification
    - **new_password**: New password (minimum 8 characters)
    """
    # Verify current password
    if not verify_password(password_data.current_password, current_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect"
        )
    
    # Check if new password is different
    if verify_password(password_data.new_password, current_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password must be different from current password"
        )
    
    # Update password
    current_user.hashed_password = get_password_hash(password_data.new_password)
    db.commit()
    db.refresh(current_user)
    
    return {"message": "Password changed successfully"}


@router.post(
    "/verify-token",
    status_code=status.HTTP_200_OK,
    summary="Verify token",
    description="Verify if a JWT token is valid."
)
def verify_token_endpoint(token: str):
    """
    Verify if a JWT token is valid.
    
    - **token**: JWT token to verify
    
    Returns token validity status and decoded payload.
    """
    payload = decode_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )
    
    return {
        "valid": True,
        "token_type": payload.get("type"),
        "user_id": payload.get("user_id") or payload.get("sub"),
        "email": payload.get("email")
    }


@router.get(
    "/admin",
    response_model=UserResponse,
    summary="Admin-only endpoint",
    description="Get current user information (Admin access only)."
)
def admin_only_endpoint(current_user: User = Depends(get_current_admin_user)):
    """
    Admin-only endpoint to get current user information.
    
    Requires:
    - Valid JWT access token
    - User must have ADMIN role
    
    Returns current admin user information.
    """
    return current_user
