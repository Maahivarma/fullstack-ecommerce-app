"""
Order schemas
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from decimal import Decimal
from datetime import datetime
from app.models.order import OrderStatus


class OrderItemBase(BaseModel):
    """Base order item schema for order creation"""
    product_id: int = Field(..., description="Product ID")
    quantity: int = Field(..., gt=0, description="Quantity to order")


class OrderItemResponse(BaseModel):
    """Schema for order item response"""
    id: int
    order_id: int
    product_id: int
    quantity: int
    price: Decimal
    product_name: Optional[str] = None
    
    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    """Base order schema"""
    shipping_address: str = Field(..., min_length=1)
    payment_method: str = Field(..., min_length=1)


class OrderCreate(OrderBase):
    """Schema for order creation"""
    order_items: List[OrderItemBase] = Field(..., min_items=1, description="List of order items (at least one required)")


class OrderStatusUpdate(BaseModel):
    """Schema for order status update"""
    status: OrderStatus


class OrderResponse(OrderBase):
    """Schema for order response"""
    id: int
    user_id: int
    total_amount: Decimal
    status: OrderStatus
    payment_status: str
    order_number: str
    created_at: datetime
    updated_at: datetime
    order_items: List[OrderItemResponse] = []
    
    class Config:
        from_attributes = True
