"""
Example protected routes demonstrating JWT authentication and role-based access control
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.user import User, UserRole
from app.auth.dependencies import (
    get_current_user,
    get_current_active_user,
    get_current_admin_user,
    require_roles
)
from app.schemas.user import UserResponse

router = APIRouter(prefix="/protected", tags=["Protected Routes"])


@router.get(
    "/public",
    summary="Public endpoint",
    description="This endpoint is accessible without authentication."
)
def public_endpoint():
    """Public endpoint - no authentication required"""
    return {"message": "This is a public endpoint", "authenticated": False}


@router.get(
    "/user-only",
    response_model=UserResponse,
    summary="User-only endpoint",
    description="This endpoint requires authentication (any active user)."
)
def user_only_endpoint(current_user: User = Depends(get_current_active_user)):
    """
    Protected endpoint - requires authentication.
    Any authenticated and active user can access this.
    """
    return current_user


@router.get(
    "/admin-only",
    response_model=UserResponse,
    summary="Admin-only endpoint",
    description="This endpoint requires admin role."
)
def admin_only_endpoint(current_user: User = Depends(get_current_admin_user)):
    """
    Admin-only endpoint - requires admin role.
    Only users with ADMIN role can access this.
    """
    return {
        "message": "This is an admin-only endpoint",
        "user": current_user,
        "role": current_user.role.value
    }


@router.get(
    "/role-based",
    summary="Role-based endpoint",
    description="This endpoint uses role-based access control."
)
def role_based_endpoint(
    current_user: User = Depends(require_roles([UserRole.ADMIN, UserRole.USER]))
):
    """
    Role-based endpoint - requires specific roles.
    Users with ADMIN or USER role can access this.
    """
    return {
        "message": "You have access to this role-based endpoint",
        "user_id": current_user.id,
        "user_email": current_user.email,
        "user_role": current_user.role.value
    }


@router.get(
    "/admin-or-user",
    summary="Admin or User endpoint",
    description="Endpoint accessible by both admin and regular users."
)
def admin_or_user_endpoint(
    current_user: User = Depends(require_roles([UserRole.ADMIN, UserRole.USER]))
):
    """Endpoint accessible by users with ADMIN or USER role"""
    return {
        "message": "Access granted",
        "user": {
            "id": current_user.id,
            "name": current_user.name,
            "email": current_user.email,
            "role": current_user.role.value
        }
    }


@router.get(
    "/user-info",
    summary="Get user information",
    description="Get detailed information about the current user."
)
def get_user_info(current_user: User = Depends(get_current_active_user)):
    """Get detailed user information"""
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role.value,
        "is_active": current_user.is_active,
        "created_at": current_user.created_at
    }
