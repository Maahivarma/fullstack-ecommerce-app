"""
Cart routes - Complete cart management system
"""
from fastapi import APIRouter, Depends, status, Body
from sqlalchemy.orm import Session
from decimal import Decimal
from app.database.session import get_db
from app.schemas.cart import (
    CartItemCreate, CartItemUpdate, CartResponse, CartItemResponse
)
from app.services.cart_service import CartService
from app.auth.dependencies import get_current_active_user
from app.models.user import User
from app.models.cart import Cart, CartItem
from app.models.product import Product
from app.core.docs import REQUEST_EXAMPLES, RESPONSE_EXAMPLES

router = APIRouter(
    prefix="/cart",
    tags=["Cart"],
    responses={
        401: {"description": "Unauthorized - Invalid or missing authentication token"},
        404: {"description": "Cart item or product not found"},
        400: {"description": "Insufficient stock or validation error"}
    }
)


@router.get(
    "",
    response_model=CartResponse,
    summary="Get user's cart",
    description="""
    Get current user's shopping cart with all items and calculated total.
    
    **Features:**
    - Returns all cart items with product information
    - Calculates total amount dynamically
    - Includes product name and price for each item
    - Automatically creates cart if it doesn't exist
    """,
    responses={
        200: {
            "description": "Cart retrieved successfully",
            "content": {
                "application/json": {
                    "example": RESPONSE_EXAMPLES["cart_response"]
                }
            }
        }
    }
)
def get_cart(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get current user's cart.
    
    Returns:
    - Cart ID and user ID
    - List of cart items with product information
    - Calculated total amount
    """
    cart = CartService.get_cart(db, current_user.id)
    
    # Build cart items with product information
    cart_items_response = []
    total_amount = Decimal(0)
    
    for item in cart.cart_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if product:
            item_total = product.price * item.quantity
            total_amount += item_total
            
            cart_items_response.append(CartItemResponse(
                id=item.id,
                cart_id=item.cart_id,
                product_id=item.product_id,
                quantity=item.quantity,
                product_name=product.name,
                product_price=float(product.price),
                created_at=item.created_at,
                updated_at=item.updated_at
            ))
    
    return CartResponse(
        id=cart.id,
        user_id=cart.user_id,
        cart_items=cart_items_response,
        total_amount=float(total_amount),
        created_at=cart.created_at,
        updated_at=cart.updated_at
    )


@router.post(
    "/items",
    response_model=CartItemResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add item to cart",
    description="""
    Add a product to the user's cart or update quantity if already exists.
    
    **Features:**
    - Validates product exists and is active
    - Checks stock availability
    - If product already in cart, increases quantity
    - Returns cart item with product information
    
    **Validation:**
    - Product must exist
    - Product must be active
    - Quantity must not exceed available stock
    """,
    responses={
        201: {
            "description": "Item added to cart successfully",
            "content": {
                "application/json": {
                    "example": RESPONSE_EXAMPLES["cart_item_response"]
                }
            }
        },
        400: {"description": "Insufficient stock or product not available"},
        404: {"description": "Product not found"}
    }
)
def add_item_to_cart(
    cart_item_data: CartItemCreate = Body(..., example=REQUEST_EXAMPLES["cart_item_create"]),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Add item to cart.
    
    - **product_id**: Product ID to add
    - **quantity**: Quantity to add
    
    If product already exists in cart, quantity will be increased.
    Validates stock availability before adding.
    """
    cart_item = CartService.add_item_to_cart(db, current_user.id, cart_item_data)
    
    # Get product info for response
    product = db.query(Product).filter(Product.id == cart_item.product_id).first()
    
    return CartItemResponse(
        id=cart_item.id,
        cart_id=cart_item.cart_id,
        product_id=cart_item.product_id,
        quantity=cart_item.quantity,
        product_name=product.name if product else None,
        product_price=float(product.price) if product else None,
        created_at=cart_item.created_at,
        updated_at=cart_item.updated_at
    )


@router.put(
    "/items/{item_id}",
    response_model=CartItemResponse,
    summary="Update cart item quantity",
    description="Update the quantity of an item in the cart."
)
def update_cart_item(
    item_id: int,
    cart_item_data: CartItemUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Update cart item quantity.
    
    - **item_id**: Cart item ID
    - **quantity**: New quantity (must be > 0)
    
    Validates stock availability before updating.
    """
    cart_item = CartService.update_cart_item(db, current_user.id, item_id, cart_item_data)
    
    # Get product info for response
    product = db.query(Product).filter(Product.id == cart_item.product_id).first()
    
    return CartItemResponse(
        id=cart_item.id,
        cart_id=cart_item.cart_id,
        product_id=cart_item.product_id,
        quantity=cart_item.quantity,
        product_name=product.name if product else None,
        product_price=float(product.price) if product else None,
        created_at=cart_item.created_at,
        updated_at=cart_item.updated_at
    )


@router.delete(
    "/items/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Remove item from cart",
    description="Remove a specific item from the cart."
)
def remove_cart_item(
    item_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Remove item from cart.
    
    - **item_id**: Cart item ID to remove
    """
    CartService.remove_cart_item(db, current_user.id, item_id)
    return None


@router.delete(
    "",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Clear cart",
    description="Remove all items from the cart."
)
def clear_cart(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Clear all items from cart.
    
    Removes all cart items for the current user.
    """
    CartService.clear_cart(db, current_user.id)
    return None
