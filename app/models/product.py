"""
Product and Category models
"""
from sqlalchemy import Column, String, Text, Numeric, Integer, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.database.base import BaseModel


class Category(BaseModel):
    """Category model"""
    __tablename__ = "categories"
    
    name = Column(String, unique=True, index=True, nullable=False)
    description = Column(Text, nullable=True)
    slug = Column(String, unique=True, index=True, nullable=False)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    products = relationship("Product", back_populates="category", cascade="all, delete-orphan")


class Product(BaseModel):
    """Product model"""
    __tablename__ = "products"
    
    name = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    stock_quantity = Column(Integer, default=0, nullable=False)
    sku = Column(String, unique=True, index=True, nullable=False)
    image_url = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    
    # Relationships
    category = relationship("Category", back_populates="products")
    order_items = relationship("OrderItem", back_populates="product")
    cart_items = relationship("CartItem", back_populates="product")
