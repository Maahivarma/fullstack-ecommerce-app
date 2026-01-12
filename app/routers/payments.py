"""
Payment routes - Mock payment workflow
"""
from fastapi import APIRouter, Depends, status, Body
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.schemas.payment import (
    PaymentCreate, PaymentResponse, PaymentConfirmation, PaymentStatusUpdate
)
from app.services.payment_service import PaymentService
from app.auth.dependencies import get_current_active_user, get_current_admin_user
from app.models.user import User
from app.core.docs import REQUEST_EXAMPLES, RESPONSE_EXAMPLES

router = APIRouter(
    prefix="/payments",
    tags=["Payments"],
    responses={
        401: {"description": "Unauthorized - Invalid or missing authentication token"},
        403: {"description": "Forbidden - Admin access required"},
        404: {"description": "Payment or order not found"},
        400: {"description": "Invalid payment amount or status"}
    }
)


@router.post(
    "",
    response_model=PaymentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create payment",
    description="""
    Create a payment record for an order.
    
    **Features:**
    - Validates order exists
    - Ensures payment amount matches order total
    - Generates unique transaction ID
    - Only one payment per order allowed
    - Sets payment status to pending
    
    **Payment Methods:**
    - credit_card
    - debit_card
    - paypal
    - bank_transfer
    - cash_on_delivery
    """,
    responses={
        201: {
            "description": "Payment created successfully",
            "content": {
                "application/json": {
                    "example": RESPONSE_EXAMPLES["payment_response"]
                }
            }
        },
        400: {"description": "Payment amount mismatch or payment already exists"},
        404: {"description": "Order not found"}
    }
)
def create_payment(
    payment_data: PaymentCreate = Body(..., example=REQUEST_EXAMPLES["payment_create"]),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Create a payment record for an order.
    
    - **order_id**: Order ID to pay for
    - **amount**: Payment amount (must match order total)
    - **payment_method**: Payment method (credit_card, debit_card, paypal, etc.)
    
    Returns payment record with pending status.
    """
    payment = PaymentService.create_payment(db, payment_data)
    return payment


@router.post(
    "/{payment_id}/process",
    response_model=PaymentResponse,
    summary="Process payment",
    description="Process a payment through mock payment gateway."
)
def process_payment(
    payment_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Process a payment (mock payment gateway).
    
    This simulates a payment gateway call and marks the payment as completed.
    In production, this would call a real payment gateway API.
    
    - **payment_id**: Payment ID to process
    
    Returns updated payment with completed status and updates order payment status.
    """
    payment = PaymentService.process_payment(db, payment_id)
    return payment


@router.post(
    "/{payment_id}/confirm",
    response_model=PaymentResponse,
    summary="Confirm payment",
    description="Confirm payment after receiving confirmation from payment gateway."
)
def confirm_payment(
    payment_id: int,
    confirmation: PaymentConfirmation,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Confirm payment after receiving confirmation from payment gateway.
    
    - **payment_id**: Payment ID
    - **transaction_id**: Transaction ID from payment gateway
    - **success**: Whether payment was successful
    - **message**: Optional message from payment gateway
    
    Updates payment status and order payment status accordingly.
    """
    payment = PaymentService.confirm_payment(db, payment_id, confirmation)
    return payment


@router.get(
    "/{payment_id}",
    response_model=PaymentResponse,
    summary="Get payment by ID",
    description="Get payment information by payment ID."
)
def get_payment(
    payment_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get payment information by ID"""
    payment = PaymentService.get_payment_by_id(db, payment_id)
    return payment


@router.patch(
    "/{payment_id}/status",
    response_model=PaymentResponse,
    summary="Update payment status",
    description="Update payment status. Admin access required."
)
def update_payment_status(
    payment_id: int,
    status_data: PaymentStatusUpdate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """
    Update payment status.
    
    **Admin only** - Requires admin role.
    
    - **payment_id**: Payment ID
    - **status**: New payment status
    - **failure_reason**: Optional failure reason
    """
    payment = PaymentService.update_payment_status(db, payment_id, status_data)
    return payment
