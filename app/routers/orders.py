"""
Order routes - Complete order management API
"""
from fastapi import APIRouter, Depends, Query, status, Body
from sqlalchemy.orm import Session
from typing import List
from app.database.session import get_db
from app.schemas.order import OrderCreate, OrderResponse, OrderStatusUpdate
from app.services.order_service import OrderService
from app.auth.dependencies import get_current_active_user, get_current_admin_user
from app.models.user import User
from app.utils.pagination import PaginatedResponse, paginate
from app.core.docs import REQUEST_EXAMPLES, RESPONSE_EXAMPLES

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
    responses={
        401: {"description": "Unauthorized - Invalid or missing authentication token"},
        403: {"description": "Forbidden - Insufficient permissions"},
        404: {"description": "Order not found"},
        422: {"description": "Validation error - Invalid input data"}
    }
)


@router.post(
    "",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Place order",
    description="""
    Create a new order from order items.
    
    **Features:**
    - Validates product availability
    - Updates stock quantities
    - Generates unique order number
    - Clears user's cart after order creation
    - Calculates total amount automatically
    
    **Process:**
    1. Validates all products exist and have sufficient stock
    2. Calculates total amount from current product prices
    3. Creates order with pending status
    4. Creates order items and updates stock
    5. Clears user's shopping cart
    """,
    responses={
        201: {
            "description": "Order created successfully",
            "content": {
                "application/json": {
                    "example": RESPONSE_EXAMPLES["order_response"]
                }
            }
        },
        400: {"description": "Insufficient stock or validation error"},
        404: {"description": "Product not found"}
    }
)
def create_order(
    order_data: OrderCreate = Body(..., example=REQUEST_EXAMPLES["order_create"]),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Place a new order.
    
    - **shipping_address**: Delivery address
    - **payment_method**: Payment method (e.g., "credit_card", "paypal")
    - **order_items**: List of items to order (product_id, quantity)
    
    Creates order, updates stock, and clears user's cart.
    """
    order = OrderService.create_order(db, current_user.id, order_data)
    return order


@router.get(
    "/my-orders",
    response_model=PaginatedResponse[OrderResponse],
    summary="Get user order history",
    description="Get paginated list of current user's orders."
)
def get_my_orders(
    page: int = Query(1, ge=1, description="Page number (starts from 1)"),
    page_size: int = Query(20, ge=1, le=100, description="Number of items per page"),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get current user's order history with pagination.
    
    - **page**: Page number (default: 1)
    - **page_size**: Items per page (default: 20, max: 100)
    
    Returns paginated list of user's orders.
    """
    skip = (page - 1) * page_size
    orders, total = OrderService.get_user_orders(db, current_user.id, skip=skip, limit=page_size)
    return paginate(orders, page=page, page_size=page_size, total=total)


@router.get(
    "",
    response_model=PaginatedResponse[OrderResponse],
    summary="Get all orders (Admin)",
    description="Get paginated list of all orders. Admin access required."
)
def get_all_orders(
    page: int = Query(1, ge=1, description="Page number (starts from 1)"),
    page_size: int = Query(20, ge=1, le=100, description="Number of items per page"),
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """
    Get all orders with pagination.
    
    **Admin only** - Requires admin role.
    
    - **page**: Page number (default: 1)
    - **page_size**: Items per page (default: 20, max: 100)
    
    Returns paginated list of all orders in the system.
    """
    skip = (page - 1) * page_size
    orders, total = OrderService.get_all_orders(db, skip=skip, limit=page_size)
    return paginate(orders, page=page, page_size=page_size, total=total)


@router.get(
    "/{order_id}",
    response_model=OrderResponse,
    summary="Get order by ID",
    description="Get a single order by ID. Users can only view their own orders."
)
def get_order(
    order_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get order by ID.
    
    Regular users can only view their own orders.
    Admins can view any order.
    """
    # Allow admins to view any order, regular users only their own
    user_id = None if current_user.role.value == "admin" else current_user.id
    order = OrderService.get_order_by_id(db, order_id, user_id=user_id)
    return order


@router.patch(
    "/{order_id}/status",
    response_model=OrderResponse,
    summary="Update order status",
    description="Update order status. Admin access required."
)
def update_order_status(
    order_id: int,
    status_data: OrderStatusUpdate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """
    Update order status.
    
    **Admin only** - Requires admin role.
    
    - **order_id**: Order ID to update
    - **status**: New order status (pending, processing, shipped, delivered, cancelled)
    
    Valid statuses: pending, processing, shipped, delivered, cancelled
    """
    order = OrderService.update_order_status(db, order_id, status_data)
    return order
