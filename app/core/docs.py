"""
OpenAPI/Swagger documentation configuration
"""
from typing import Dict, Any

# Common response examples
RESPONSE_EXAMPLES: Dict[str, Any] = {
    "user_response": {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "role": "user",
        "is_active": True,
        "created_at": "2024-01-01T12:00:00Z"
    },
    "token_response": {
        "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJlbWFpbCI6ImpvaG5AZXhhbXBsZS5jb20iLCJleHAiOjE3MDQxMDI0MDB9.example",
        "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJlbWFpbCI6ImpvaG5AZXhhbXBsZS5jb20iLCJleHAiOjE3MDQ2NjcyMDB9.example",
        "token_type": "bearer"
    },
    "product_response": {
        "id": 1,
        "name": "Laptop",
        "description": "High-performance laptop",
        "price": 999.99,
        "stock_quantity": 50,
        "sku": "LAP-001",
        "image_url": "https://example.com/laptop.jpg",
        "category_id": 1,
        "is_active": True,
        "created_at": "2024-01-01T12:00:00Z",
        "updated_at": "2024-01-01T12:00:00Z",
        "category": {
            "id": 1,
            "name": "Electronics",
            "slug": "electronics",
            "is_active": True,
            "created_at": "2024-01-01T12:00:00Z"
        }
    },
    "order_response": {
        "id": 1,
        "user_id": 1,
        "total_amount": 1999.98,
        "status": "pending",
        "payment_status": "pending",
        "order_number": "ORD-A1B2C3D4E5F6",
        "shipping_address": "123 Main St, City, State, ZIP",
        "payment_method": "credit_card",
        "created_at": "2024-01-01T12:00:00Z",
        "updated_at": "2024-01-01T12:00:00Z",
        "order_items": [
            {
                "id": 1,
                "order_id": 1,
                "product_id": 1,
                "quantity": 2,
                "price": 999.99,
                "product_name": "Laptop"
            }
        ]
    },
    "payment_response": {
        "id": 1,
        "order_id": 1,
        "amount": 1999.98,
        "payment_method": "credit_card",
        "status": "completed",
        "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
        "payment_gateway_response": "Payment processed successfully",
        "failure_reason": None,
        "created_at": "2024-01-01T12:00:00Z",
        "updated_at": "2024-01-01T12:01:00Z"
    },
    "cart_response": {
        "id": 1,
        "user_id": 1,
        "cart_items": [
            {
                "id": 1,
                "cart_id": 1,
                "product_id": 1,
                "quantity": 2,
                "product_name": "Laptop",
                "product_price": 999.99,
                "created_at": "2024-01-01T12:00:00Z",
                "updated_at": "2024-01-01T12:00:00Z"
            }
        ],
        "total_amount": 1999.98,
        "created_at": "2024-01-01T12:00:00Z",
        "updated_at": "2024-01-01T12:00:00Z"
    },
    "cart_item_response": {
        "id": 1,
        "cart_id": 1,
        "product_id": 1,
        "quantity": 2,
        "product_name": "Laptop",
        "product_price": 999.99,
        "created_at": "2024-01-01T12:00:00Z",
        "updated_at": "2024-01-01T12:00:00Z"
    }
}

# Request examples
REQUEST_EXAMPLES: Dict[str, Any] = {
    "user_create": {
        "name": "John Doe",
        "email": "john@example.com",
        "password": "securepassword123",
        "role": "user"
    },
    "user_login": {
        "email": "john@example.com",
        "password": "securepassword123"
    },
    "product_create": {
        "name": "Laptop",
        "description": "High-performance laptop with latest processor",
        "price": 999.99,
        "stock_quantity": 50,
        "sku": "LAP-001",
        "image_url": "https://example.com/laptop.jpg",
        "category_id": 1
    },
    "order_create": {
        "shipping_address": "123 Main St, City, State, ZIP",
        "payment_method": "credit_card",
        "order_items": [
            {
                "product_id": 1,
                "quantity": 2
            }
        ]
    },
    "payment_create": {
        "order_id": 1,
        "amount": 1999.98,
        "payment_method": "credit_card"
    },
    "cart_item_create": {
        "product_id": 1,
        "quantity": 2
    }
}
