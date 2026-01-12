"""
Database session management with SQLAlchemy
Supports both SQLite (default) and PostgreSQL
"""
from sqlalchemy import create_engine, event, pool, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker, Session, scoped_session
from sqlalchemy.pool import QueuePool, StaticPool, NullPool
from contextlib import contextmanager
from typing import Generator
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

# Determine database type from URL
is_sqlite = settings.DATABASE_URL.startswith("sqlite")
is_postgresql = settings.DATABASE_URL.startswith("postgresql")

# Build engine configuration based on database type
engine_kwargs = {
    "echo": settings.DB_ECHO,
    "future": True,  # Use SQLAlchemy 2.0 style
}

if is_sqlite:
    # SQLite configuration
    engine_kwargs.update({
        "poolclass": StaticPool,  # SQLite doesn't support connection pooling like PostgreSQL
        "connect_args": {
            "check_same_thread": False,  # Allow SQLite to work with FastAPI
            "timeout": 20
        },
        "execution_options": {
            "autocommit": False
        }
    })
    logger.info("Using SQLite database")
elif is_postgresql:
    # PostgreSQL configuration
    engine_kwargs.update({
        "poolclass": QueuePool,
        "pool_size": settings.DB_POOL_SIZE,
        "max_overflow": settings.DB_MAX_OVERFLOW,
        "pool_timeout": settings.DB_POOL_TIMEOUT,
        "pool_recycle": settings.DB_POOL_RECYCLE,
        "pool_pre_ping": settings.DB_POOL_PRE_PING,
        "connect_args": {
            "connect_timeout": 10,
            "application_name": settings.APP_NAME,
            "options": "-c timezone=utc"
        },
        "isolation_level": settings.DB_ISOLATION_LEVEL,
        "execution_options": {
            "autocommit": False,
            "isolation_level": settings.DB_ISOLATION_LEVEL
        }
    })
    logger.info("Using PostgreSQL database")
else:
    # Default configuration for other databases
    logger.warning(f"Unknown database type from URL: {settings.DATABASE_URL}. Using default configuration.")
    engine_kwargs.update({
        "poolclass": QueuePool,
        "pool_pre_ping": True,
    })

# Create engine
engine = create_engine(settings.DATABASE_URL, **engine_kwargs)

# Session factory
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
    class_=Session
)

# Scoped session for thread-safe operations
ScopedSession = scoped_session(SessionLocal)


@event.listens_for(Engine, "connect")
def set_database_pragma(dbapi_conn, connection_record):
    """Set database-specific connection parameters"""
    if is_sqlite:
        # SQLite-specific settings
        dbapi_conn.execute("PRAGMA foreign_keys=ON")
        dbapi_conn.execute("PRAGMA journal_mode=WAL")
        dbapi_conn.execute("PRAGMA synchronous=NORMAL")
    elif is_postgresql:
        # PostgreSQL-specific settings
        with dbapi_conn.cursor() as cursor:
            # Set timezone to UTC
            cursor.execute("SET timezone = 'UTC'")
            # Enable UUID extension if needed (optional)
            # cursor.execute("CREATE EXTENSION IF NOT EXISTS \"uuid-ossp\"")


@event.listens_for(Engine, "checkout")
def receive_checkout(dbapi_conn, connection_record, connection_proxy):
    """Log connection checkout for debugging"""
    if settings.DEBUG:
        logger.debug("Connection checked out from pool")


def get_db() -> Generator[Session, None, None]:
    """
    Dependency function to get database session.
    Yields a database session and ensures it's closed after use.
    
    Usage:
        @app.get("/items")
        def get_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    """
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


@contextmanager
def get_db_context() -> Generator[Session, None, None]:
    """
    Context manager for database sessions.
    Useful for background tasks or scripts.
    
    Usage:
        with get_db_context() as db:
            user = db.query(User).first()
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_scoped_session() -> Session:
    """
    Get a scoped session for thread-safe operations.
    Remember to remove the session after use.
    
    Usage:
        session = get_scoped_session()
        try:
            user = session.query(User).first()
        finally:
            ScopedSession.remove()
    """
    return ScopedSession()


def check_database_connection() -> bool:
    """
    Check if database connection is healthy.
    Returns True if connection is successful, False otherwise.
    """
    try:
        with engine.connect() as connection:
            # Use text() for SQLAlchemy 2.0 compatibility
            connection.execute(text("SELECT 1"))
        return True
    except Exception as e:
        logger.error(f"Database connection check failed: {e}")
        return False


def init_db() -> None:
    """
    Initialize database by creating all tables.
    Note: In production, use Alembic migrations instead.
    """
    try:
        from app.database.base import Base
        from app.models import User, Product, Category, Order, OrderItem, Cart, CartItem
        
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise


def drop_db() -> None:
    """
    Drop all database tables.
    WARNING: This will delete all data. Use with caution!
    """
    try:
        from app.database.base import Base
        
        Base.metadata.drop_all(bind=engine)
        logger.warning("All database tables dropped")
    except Exception as e:
        logger.error(f"Failed to drop database tables: {e}")
        raise
