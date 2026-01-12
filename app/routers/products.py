"""
Product routes - Complete product management API
"""
from fastapi import APIRouter, Depends, Query, status, Body
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database.session import get_db
from app.schemas.product import (
    ProductCreate, ProductUpdate, ProductResponse,
    CategoryCreate, CategoryResponse
)
from app.services.product_service import ProductService
from app.auth.dependencies import get_current_active_user, get_current_admin_user
from app.models.user import User
from app.utils.pagination import PaginatedResponse, paginate
from app.core.docs import REQUEST_EXAMPLES, RESPONSE_EXAMPLES

router = APIRouter(
    prefix="/products",
    tags=["Products"],
    responses={
        401: {"description": "Unauthorized - Invalid or missing authentication token"},
        403: {"description": "Forbidden - Admin access required"},
        404: {"description": "Product or category not found"},
        422: {"description": "Validation error - Invalid input data"}
    }
)


# Category routes
@router.post("/categories", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(
    category_data: CategoryCreate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Create a new category (Admin only)"""
    category = ProductService.create_category(db, category_data)
    return category


@router.get("/categories", response_model=List[CategoryResponse])
def get_categories(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all categories"""
    categories = ProductService.get_categories(db, skip=skip, limit=limit)
    return categories


@router.get("/categories/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db)):
    """Get category by ID"""
    category = ProductService.get_category_by_id(db, category_id)
    return category


# Product routes
@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
    description="""
    Create a new product in the catalog.
    
    **Admin only** - Requires admin role.
    
    **Features:**
    - Validates category exists
    - Checks for duplicate SKU
    - Sets product as active by default
    
    **Validation:**
    - Name: 1-200 characters
    - Price: Must be greater than 0
    - Stock quantity: Must be 0 or greater
    - SKU: Must be unique
    """,
    responses={
        201: {
            "description": "Product created successfully",
            "content": {
                "application/json": {
                    "example": RESPONSE_EXAMPLES["product_response"]
                }
            }
        },
        400: {"description": "Duplicate SKU or validation error"},
        403: {"description": "Admin access required"}
    }
)
def create_product(
    product_data: ProductCreate = Body(..., example=REQUEST_EXAMPLES["product_create"]),
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """
    Create a new product.
    
    **Admin only** - Requires admin role.
    
    - **name**: Product name
    - **description**: Product description
    - **price**: Product price (must be > 0)
    - **stock_quantity**: Available stock
    - **sku**: Unique product SKU
    - **image_url**: Product image URL (optional)
    - **category_id**: Category ID
    """
    product = ProductService.create_product(db, product_data)
    return product


@router.get(
    "",
    response_model=PaginatedResponse[ProductResponse],
    summary="Get all products",
    description="""
    Get all products with pagination, search, and category filtering.
    
    **Features:**
    - Pagination support (page and page_size)
    - Search in product name and description
    - Filter by category ID
    - Returns only active products
    - Includes category information
    
    **Query Parameters:**
    - `page`: Page number (default: 1, minimum: 1)
    - `page_size`: Items per page (default: 20, max: 100)
    - `category_id`: Optional category filter
    - `search`: Optional search term (searches name and description)
    """,
    responses={
        200: {
            "description": "Products retrieved successfully",
            "content": {
                "application/json": {
                    "example": {
                        "items": [RESPONSE_EXAMPLES["product_response"]],
                        "total": 100,
                        "page": 1,
                        "page_size": 20,
                        "pages": 5
                    }
                }
            }
        }
    }
)
def get_products(
    page: int = Query(1, ge=1, description="Page number (starts from 1)"),
    page_size: int = Query(20, ge=1, le=100, description="Number of items per page"),
    category_id: Optional[int] = Query(None, description="Filter by category ID"),
    search: Optional[str] = Query(None, description="Search in product name and description"),
    db: Session = Depends(get_db)
):
    """
    Get all products with pagination, search, and category filtering.
    
    - **page**: Page number (default: 1)
    - **page_size**: Items per page (default: 20, max: 100)
    - **category_id**: Optional category filter
    - **search**: Optional search term (searches in name and description)
    
    Returns paginated list of products.
    """
    skip = (page - 1) * page_size
    products, total = ProductService.get_products(
        db, skip=skip, limit=page_size, category_id=category_id, search=search
    )
    
    return paginate(products, page=page, page_size=page_size, total=total)


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Get product by ID",
    description="Get a single product by its ID."
)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """
    Get a single product by ID.
    
    - **product_id**: Product ID
    
    Returns product details including category information.
    """
    product = ProductService.get_product_by_id(db, product_id)
    return product


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Update a product",
    description="Update product information. Admin access required."
)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """
    Update a product.
    
    **Admin only** - Requires admin role.
    
    - **product_id**: Product ID to update
    - All fields in product_data are optional
    - Only provided fields will be updated
    """
    product = ProductService.update_product(db, product_id, product_data)
    return product


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a product",
    description="Delete (soft delete) a product. Admin access required."
)
def delete_product(
    product_id: int,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """
    Delete a product (soft delete - sets is_active=False).
    
    **Admin only** - Requires admin role.
    
    - **product_id**: Product ID to delete
    """
    ProductService.delete_product(db, product_id)
    return None
