"""
Payment schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal
from datetime import datetime
from app.models.payment import PaymentStatus, PaymentMethod


class PaymentBase(BaseModel):
    """Base payment schema"""
    amount: Decimal = Field(..., gt=0, description="Payment amount")
    payment_method: PaymentMethod = Field(..., description="Payment method")


class PaymentCreate(PaymentBase):
    """Schema for payment creation"""
    order_id: int = Field(..., description="Order ID to pay for")


class PaymentResponse(PaymentBase):
    """Schema for payment response"""
    id: int
    order_id: int
    status: PaymentStatus
    transaction_id: Optional[str] = None
    payment_gateway_response: Optional[str] = None
    failure_reason: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class PaymentStatusUpdate(BaseModel):
    """Schema for payment status update"""
    status: PaymentStatus
    failure_reason: Optional[str] = None


class PaymentConfirmation(BaseModel):
    """Schema for payment confirmation"""
    transaction_id: str = Field(..., description="Transaction ID from payment gateway")
    success: bool = Field(..., description="Payment success status")
    message: Optional[str] = Field(None, description="Payment gateway message")
