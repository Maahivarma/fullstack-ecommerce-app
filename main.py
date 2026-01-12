"""
FastAPI application entry point
"""
import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from app.core.config import settings
from app.core.exceptions import (
    AppException,
    app_exception_handler,
    validation_exception_handler,
    integrity_error_handler,
    sqlalchemy_error_handler,
    general_exception_handler
)
from app.database.base import Base
from app.database.session import engine, check_database_connection, init_db
from app.routers import auth, users, products, orders, cart, payments, protected_example

# Configure logging
logging.basicConfig(
    level=logging.DEBUG if settings.DEBUG else logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def validate_settings():
    """Validate and log configuration settings"""
    logger.info("=" * 60)
    logger.info("Starting FastAPI Application")
    logger.info("=" * 60)
    
    # Log application settings
    logger.info(f"Application: {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info(f"Debug Mode: {settings.DEBUG}")
    logger.info(f"API Prefix: {settings.API_V1_PREFIX}")
    
    # Log database configuration
    db_type = "SQLite" if settings.DATABASE_URL.startswith("sqlite") else "PostgreSQL" if settings.DATABASE_URL.startswith("postgresql") else "Unknown"
    logger.info(f"Database Type: {db_type}")
    logger.info(f"Database URL: {settings.DATABASE_URL.split('@')[-1] if '@' in settings.DATABASE_URL else settings.DATABASE_URL}")
    
    # Validate critical settings
    warnings = []
    
    # Check if using default secret key (security warning)
    if settings.SECRET_KEY == "dev-secret-key-change-in-production-use-secrets-token-urlsafe-32" or len(settings.SECRET_KEY) < 32:
        warnings.append("SECRET_KEY is using default or weak value. Change it in production!")
    
    # Check database URL
    if not settings.DATABASE_URL:
        warnings.append("DATABASE_URL is not set. Using default SQLite database.")
    
    # Log warnings
    if warnings:
        logger.warning("Configuration Warnings:")
        for warning in warnings:
            logger.warning(f"  ⚠ {warning}")
    else:
        logger.info("✓ All critical settings validated")
    
    logger.info("=" * 60)


def validate_database_connection():
    """Validate database connection on startup"""
    try:
        logger.info("Validating database connection...")
        if check_database_connection():
            logger.info("✓ Database connection successful")
            
            # Initialize database tables in debug mode
            if settings.DEBUG:
                try:
                    logger.info("Initializing database tables (DEBUG mode)...")
                    init_db()
                    logger.info("✓ Database tables initialized")
                except Exception as e:
                    logger.warning(f"Database initialization skipped: {e}")
                    logger.info("Note: In production, use Alembic migrations instead")
        else:
            logger.error("✗ Database connection failed")
            logger.warning("Application will start but database operations may fail")
    except Exception as e:
        logger.error(f"✗ Database validation error: {e}")
        logger.warning("Application will start but database operations may fail")


# Validate settings on import
validate_settings()

# Initialize FastAPI app with enhanced OpenAPI documentation
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    ## Production-ready E-commerce API
    
    A comprehensive e-commerce backend API built with FastAPI, featuring:
    
    * 🔐 **JWT Authentication** - Secure user authentication and authorization
    * 👥 **User Management** - User registration, login, and profile management
    * 🛍️ **Product Management** - CRUD operations for products and categories
    * 🛒 **Shopping Cart** - Add, update, and manage cart items
    * 📦 **Order Management** - Place orders, view history, and track status
    * 💳 **Payment Processing** - Mock payment workflow with status tracking
    * 🔒 **Role-Based Access Control** - Admin and user role management
    
    ### Features
    
    * RESTful API design
    * Comprehensive input validation
    * Global exception handling
    * Pagination support
    * SQLite (default) and PostgreSQL database support
    * Production-ready error handling
    
    ### Authentication
    
    Most endpoints require JWT authentication. Include the token in the Authorization header:
    ```
    Authorization: Bearer <your_access_token>
    ```
    
    Get your token by registering and logging in through the `/api/v1/auth/register` and `/api/v1/auth/login` endpoints.
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_tags=[
        {
            "name": "Authentication",
            "description": "User authentication and authorization endpoints. Register, login, and manage user sessions."
        },
        {
            "name": "Users",
            "description": "User profile management endpoints. View and update user information."
        },
        {
            "name": "Products",
            "description": "Product and category management. Browse products, search, filter by category. Admin can create, update, and delete products."
        },
        {
            "name": "Cart",
            "description": "Shopping cart management. Add items, update quantities, remove items, and view cart with calculated totals."
        },
        {
            "name": "Orders",
            "description": "Order management. Place orders, view order history, and track order status. Admin can view all orders and update status."
        },
        {
            "name": "Payments",
            "description": "Payment processing endpoints. Create payments, process through mock gateway, and confirm payments."
        },
        {
            "name": "Protected Routes",
            "description": "Example protected routes demonstrating authentication and role-based access control."
        }
    ],
    contact={
        "name": "API Support",
        "email": "support@ecommerce-api.com"
    },
    license_info={
        "name": "MIT",
    }
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register exception handlers
app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(IntegrityError, integrity_error_handler)
app.add_exception_handler(SQLAlchemyError, sqlalchemy_error_handler)
app.add_exception_handler(Exception, general_exception_handler)

# Startup event: Validate database connection
@app.on_event("startup")
async def startup_event():
    """Run validation on application startup"""
    validate_database_connection()
    logger.info("FastAPI application started successfully")
    logger.info(f"API Documentation available at: http://localhost:8000/docs")


# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on application shutdown"""
    logger.info("FastAPI application shutting down...")


# Include routers
app.include_router(auth.router, prefix=settings.API_V1_PREFIX)
app.include_router(users.router, prefix=settings.API_V1_PREFIX)
app.include_router(products.router, prefix=settings.API_V1_PREFIX)
app.include_router(orders.router, prefix=settings.API_V1_PREFIX)
app.include_router(cart.router, prefix=settings.API_V1_PREFIX)
app.include_router(payments.router, prefix=settings.API_V1_PREFIX)
app.include_router(protected_example.router, prefix=settings.API_V1_PREFIX)


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Welcome to E-commerce API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    from app.database.session import check_database_connection
    from app.database.connection import test_connection
    
    db_status = check_database_connection()
    db_info = test_connection()
    
    return {
        "status": "healthy" if db_status else "unhealthy",
        "database": db_info
    }
