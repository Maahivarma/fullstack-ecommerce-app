"""
Payment service for business logic
"""
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import Optional
from decimal import Decimal
import uuid
from app.models.payment import Payment, PaymentStatus, PaymentMethod
from app.models.order import Order, OrderStatus
from app.schemas.payment import PaymentCreate, PaymentStatusUpdate, PaymentConfirmation


class PaymentService:
    """Payment service class"""
    
    @staticmethod
    def create_payment(db: Session, payment_data: PaymentCreate) -> Payment:
        """
        Create a payment record for an order.
        
        Args:
            db: Database session
            payment_data: Payment creation data
            
        Returns:
            Created payment record
        """
        # Verify order exists
        order = db.query(Order).filter(Order.id == payment_data.order_id).first()
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )
        
        # Check if payment already exists for this order
        existing_payment = db.query(Payment).filter(Payment.order_id == payment_data.order_id).first()
        if existing_payment:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Payment already exists for this order"
            )
        
        # Validate payment amount matches order total
        if payment_data.amount != order.total_amount:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Payment amount {payment_data.amount} does not match order total {order.total_amount}"
            )
        
        # Generate transaction ID
        transaction_id = f"TXN-{uuid.uuid4().hex[:16].upper()}"
        
        # Create payment record
        db_payment = Payment(
            order_id=payment_data.order_id,
            amount=payment_data.amount,
            payment_method=payment_data.payment_method,
            status=PaymentStatus.PENDING,
            transaction_id=transaction_id
        )
        db.add(db_payment)
        db.commit()
        db.refresh(db_payment)
        
        return db_payment
    
    @staticmethod
    def process_payment(db: Session, payment_id: int) -> Payment:
        """
        Process a payment (mock payment gateway).
        
        In a real implementation, this would call an external payment gateway.
        For now, we simulate a successful payment.
        
        Args:
            db: Database session
            payment_id: Payment ID to process
            
        Returns:
            Updated payment record
        """
        payment = db.query(Payment).filter(Payment.id == payment_id).first()
        if not payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payment not found"
            )
        
        if payment.status != PaymentStatus.PENDING:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Payment is not in pending status. Current status: {payment.status.value}"
            )
        
        # Mock payment processing - simulate success
        # In production, this would call a real payment gateway
        payment.status = PaymentStatus.PROCESSING
        db.commit()
        db.refresh(payment)
        
        # Simulate payment gateway response (successful)
        payment.status = PaymentStatus.COMPLETED
        payment.payment_gateway_response = '{"status": "success", "message": "Payment processed successfully"}'
        db.commit()
        db.refresh(payment)
        
        # Update order payment status
        order = db.query(Order).filter(Order.id == payment.order_id).first()
        if order:
            order.payment_status = "paid"
            if order.status == OrderStatus.PENDING:
                order.status = OrderStatus.PROCESSING
            db.commit()
        
        return payment
    
    @staticmethod
    def confirm_payment(
        db: Session,
        payment_id: int,
        confirmation: PaymentConfirmation
    ) -> Payment:
        """
        Confirm payment after receiving confirmation from payment gateway.
        
        Args:
            db: Database session
            payment_id: Payment ID
            confirmation: Payment confirmation data
            
        Returns:
            Updated payment record
        """
        payment = db.query(Payment).filter(Payment.id == payment_id).first()
        if not payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payment not found"
            )
        
        if confirmation.success:
            payment.status = PaymentStatus.COMPLETED
            payment.transaction_id = confirmation.transaction_id
            payment.payment_gateway_response = confirmation.message or "Payment confirmed"
            
            # Update order payment status
            order = db.query(Order).filter(Order.id == payment.order_id).first()
            if order:
                order.payment_status = "paid"
                if order.status == OrderStatus.PENDING:
                    order.status = OrderStatus.PROCESSING
        else:
            payment.status = PaymentStatus.FAILED
            payment.failure_reason = confirmation.message or "Payment failed"
            
            # Update order payment status
            order = db.query(Order).filter(Order.id == payment.order_id).first()
            if order:
                order.payment_status = "failed"
        
        db.commit()
        db.refresh(payment)
        return payment
    
    @staticmethod
    def get_payment_by_id(db: Session, payment_id: int) -> Payment:
        """Get payment by ID"""
        payment = db.query(Payment).filter(Payment.id == payment_id).first()
        if not payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Payment not found"
            )
        return payment
    
    @staticmethod
    def get_payment_by_order_id(db: Session, order_id: int) -> Optional[Payment]:
        """Get payment by order ID"""
        return db.query(Payment).filter(Payment.order_id == order_id).first()
    
    @staticmethod
    def update_payment_status(
        db: Session,
        payment_id: int,
        status_data: PaymentStatusUpdate
    ) -> Payment:
        """Update payment status"""
        payment = PaymentService.get_payment_by_id(db, payment_id)
        payment.status = status_data.status
        if status_data.failure_reason:
            payment.failure_reason = status_data.failure_reason
        
        # Update order payment status based on payment status
        order = db.query(Order).filter(Order.id == payment.order_id).first()
        if order:
            if status_data.status == PaymentStatus.COMPLETED:
                order.payment_status = "paid"
            elif status_data.status == PaymentStatus.FAILED:
                order.payment_status = "failed"
            elif status_data.status == PaymentStatus.REFUNDED:
                order.payment_status = "refunded"
        
        db.commit()
        db.refresh(payment)
        return payment
