"""
Cart service for business logic
"""
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.cart import Cart, CartItem
from app.models.product import Product
from app.schemas.cart import CartItemCreate, CartItemUpdate


class CartService:
    """Cart service class"""
    
    @staticmethod
    def get_or_create_cart(db: Session, user_id: int) -> Cart:
        """Get or create cart for user"""
        cart = db.query(Cart).filter(Cart.user_id == user_id).first()
        if not cart:
            cart = Cart(user_id=user_id)
            db.add(cart)
            db.commit()
            db.refresh(cart)
        return cart
    
    @staticmethod
    def add_item_to_cart(
        db: Session,
        user_id: int,
        cart_item_data: CartItemCreate
    ) -> CartItem:
        """Add item to cart"""
        cart = CartService.get_or_create_cart(db, user_id)
        
        # Verify product exists and is available
        product = db.query(Product).filter(Product.id == cart_item_data.product_id).first()
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )
        
        if not product.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product is not available"
            )
        
        # Check if item already exists in cart
        existing_item = db.query(CartItem).filter(
            CartItem.cart_id == cart.id,
            CartItem.product_id == cart_item_data.product_id
        ).first()
        
        if existing_item:
            # Update quantity
            new_quantity = existing_item.quantity + cart_item_data.quantity
            if new_quantity > product.stock_quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient stock"
                )
            existing_item.quantity = new_quantity
            db.commit()
            db.refresh(existing_item)
            return existing_item
        else:
            # Create new cart item
            if cart_item_data.quantity > product.stock_quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient stock"
                )
            
            db_cart_item = CartItem(
                cart_id=cart.id,
                product_id=cart_item_data.product_id,
                quantity=cart_item_data.quantity
            )
            db.add(db_cart_item)
            db.commit()
            db.refresh(db_cart_item)
            return db_cart_item
    
    @staticmethod
    def get_cart(db: Session, user_id: int) -> Cart:
        """
        Get user's cart with calculated totals.
        
        Returns cart with cart_items loaded and total_amount calculated.
        """
        cart = CartService.get_or_create_cart(db, user_id)
        
        # Calculate total amount
        total = 0
        for item in cart.cart_items:
            product = db.query(Product).filter(Product.id == item.product_id).first()
            if product:
                total += float(product.price) * item.quantity
        
        # Store total in a way that can be accessed (we'll use a property or add to response)
        cart._total_amount = total
        
        return cart
    
    @staticmethod
    def update_cart_item(
        db: Session,
        user_id: int,
        item_id: int,
        cart_item_data: CartItemUpdate
    ) -> CartItem:
        """Update cart item quantity"""
        cart = CartService.get_or_create_cart(db, user_id)
        
        cart_item = db.query(CartItem).filter(
            CartItem.id == item_id,
            CartItem.cart_id == cart.id
        ).first()
        
        if not cart_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cart item not found"
            )
        
        # Verify stock availability
        product = db.query(Product).filter(Product.id == cart_item.product_id).first()
        if cart_item_data.quantity > product.stock_quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Insufficient stock"
            )
        
        cart_item.quantity = cart_item_data.quantity
        db.commit()
        db.refresh(cart_item)
        return cart_item
    
    @staticmethod
    def remove_cart_item(db: Session, user_id: int, item_id: int) -> None:
        """Remove item from cart"""
        cart = CartService.get_or_create_cart(db, user_id)
        
        cart_item = db.query(CartItem).filter(
            CartItem.id == item_id,
            CartItem.cart_id == cart.id
        ).first()
        
        if not cart_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cart item not found"
            )
        
        db.delete(cart_item)
        db.commit()
    
    @staticmethod
    def clear_cart(db: Session, user_id: int) -> None:
        """Clear all items from cart"""
        cart = CartService.get_or_create_cart(db, user_id)
        db.query(CartItem).filter(CartItem.cart_id == cart.id).delete()
        db.commit()
