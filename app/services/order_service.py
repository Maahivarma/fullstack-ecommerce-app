"""
Order service for business logic
"""
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import List
from decimal import Decimal
import uuid
from app.models.order import Order, OrderItem, OrderStatus
from app.models.product import Product
from app.models.cart import Cart, CartItem
from app.schemas.order import OrderCreate, OrderStatusUpdate


class OrderService:
    """Order service class"""
    
    @staticmethod
    def create_order(db: Session, user_id: int, order_data: OrderCreate) -> Order:
        """Create a new order"""
        total_amount = Decimal(0)
        order_items_data = []
        
        # Validate products and calculate total
        for item in order_data.order_items:
            product = db.query(Product).filter(Product.id == item.product_id).first()
            if not product:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product with ID {item.product_id} not found"
                )
            
            if product.stock_quantity < item.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock for product {product.name}"
                )
            
            item_total = product.price * item.quantity
            total_amount += item_total
            
            order_items_data.append({
                "product_id": item.product_id,
                "quantity": item.quantity,
                "price": product.price
            })
        
        # Create order
        order_number = f"ORD-{uuid.uuid4().hex[:12].upper()}"
        db_order = Order(
            user_id=user_id,
            total_amount=total_amount,
            shipping_address=order_data.shipping_address,
            payment_method=order_data.payment_method,
            order_number=order_number
        )
        db.add(db_order)
        db.flush()
        
        # Create order items and update stock
        for item_data in order_items_data:
            product = db.query(Product).filter(Product.id == item_data["product_id"]).first()
            product.stock_quantity -= item_data["quantity"]
            
            db_order_item = OrderItem(
                order_id=db_order.id,
                product_id=item_data["product_id"],
                quantity=item_data["quantity"],
                price=item_data["price"]
            )
            db.add(db_order_item)
        
        # Clear user's cart
        cart = db.query(Cart).filter(Cart.user_id == user_id).first()
        if cart:
            db.query(CartItem).filter(CartItem.cart_id == cart.id).delete()
        
        db.commit()
        db.refresh(db_order)
        return db_order
    
    @staticmethod
    def get_user_orders(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> tuple[List[Order], int]:
        """
        Get all orders for a user.
        
        Returns:
            Tuple of (orders list, total count)
        """
        query = db.query(Order).filter(Order.user_id == user_id)
        total = query.count()
        orders = query.order_by(Order.created_at.desc()).offset(skip).limit(limit).all()
        return orders, total
    
    @staticmethod
    def get_all_orders(db: Session, skip: int = 0, limit: int = 100) -> tuple[List[Order], int]:
        """
        Get all orders (admin only).
        
        Returns:
            Tuple of (orders list, total count)
        """
        query = db.query(Order)
        total = query.count()
        orders = query.order_by(Order.created_at.desc()).offset(skip).limit(limit).all()
        return orders, total
    
    @staticmethod
    def get_order_by_id(db: Session, order_id: int, user_id: int = None) -> Order:
        """Get order by ID"""
        query = db.query(Order).filter(Order.id == order_id)
        
        if user_id:
            query = query.filter(Order.user_id == user_id)
        
        order = query.first()
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )
        return order
    
    @staticmethod
    def update_order_status(
        db: Session,
        order_id: int,
        status_data: OrderStatusUpdate
    ) -> Order:
        """Update order status"""
        order = OrderService.get_order_by_id(db, order_id)
        order.status = status_data.status
        db.commit()
        db.refresh(order)
        return order
