"""
Cart schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class CartItemBase(BaseModel):
    """Base cart item schema"""
    product_id: int
    quantity: int = Field(..., gt=0)


class CartItemCreate(CartItemBase):
    """Schema for cart item creation"""
    pass


class CartItemUpdate(BaseModel):
    """Schema for cart item update"""
    quantity: int = Field(..., gt=0)


class CartItemResponse(CartItemBase):
    """Schema for cart item response"""
    id: int
    cart_id: int
    product_name: Optional[str] = None
    product_price: Optional[float] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    """Schema for cart response"""
    id: int
    user_id: int
    cart_items: List[CartItemResponse] = []
    total_amount: Optional[float] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
