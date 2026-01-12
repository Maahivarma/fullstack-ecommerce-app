"""
Payment model
"""
from sqlalchemy import Column, String, Numeric, Integer, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
import enum
from app.database.base import BaseModel


class PaymentStatus(str, enum.Enum):
    """Payment status enumeration"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"
    CANCELLED = "cancelled"


class PaymentMethod(str, enum.Enum):
    """Payment method enumeration"""
    CREDIT_CARD = "credit_card"
    DEBIT_CARD = "debit_card"
    PAYPAL = "paypal"
    BANK_TRANSFER = "bank_transfer"
    CASH_ON_DELIVERY = "cash_on_delivery"


class Payment(BaseModel):
    """Payment model"""
    __tablename__ = "payments"
    
    order_id = Column(Integer, ForeignKey("orders.id"), unique=True, nullable=False, index=True)
    amount = Column(Numeric(10, 2), nullable=False)
    payment_method = Column(SQLEnum(PaymentMethod), nullable=False)
    status = Column(SQLEnum(PaymentStatus), default=PaymentStatus.PENDING, nullable=False)
    transaction_id = Column(String, unique=True, index=True, nullable=True)
    payment_gateway_response = Column(String, nullable=True)  # Store gateway response JSON
    failure_reason = Column(String, nullable=True)
    
    # Relationships
    order = relationship("Order", back_populates="payment", uselist=False)
