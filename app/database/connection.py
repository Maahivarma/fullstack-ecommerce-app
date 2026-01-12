"""
Database connection utilities and helpers
Supports both SQLite and PostgreSQL
"""
from sqlalchemy import text
from sqlalchemy.orm import Session
from typing import Optional, Dict, Any
import logging
from app.database.session import engine, SessionLocal
from app.core.config import settings

logger = logging.getLogger(__name__)

# Determine database type from URL
is_sqlite = settings.DATABASE_URL.startswith("sqlite")
is_postgresql = settings.DATABASE_URL.startswith("postgresql")


def execute_raw_sql(query: str, params: Optional[Dict[str, Any]] = None) -> Any:
    """
    Execute raw SQL query.
    
    Args:
        query: SQL query string
        params: Optional query parameters
        
    Returns:
        Query result
        
    Example:
        result = execute_raw_sql("SELECT * FROM users WHERE id = :id", {"id": 1})
    """
    with engine.connect() as connection:
        result = connection.execute(text(query), params or {})
        return result.fetchall()


def get_database_info() -> Dict[str, Any]:
    """
    Get database information (SQLite or PostgreSQL).
    
    Returns:
        Dictionary with database version, name, and connection info
    """
    try:
        with engine.connect() as connection:
            if is_postgresql:
                # PostgreSQL-specific queries
                version_result = connection.execute(text("SELECT version()"))
                version = version_result.scalar()
                
                db_name_result = connection.execute(text("SELECT current_database()"))
                db_name = db_name_result.scalar()
                
                conn_count_result = connection.execute(
                    text("SELECT count(*) FROM pg_stat_activity WHERE datname = current_database()")
                )
                conn_count = conn_count_result.scalar()
                
                return {
                    "database_type": "PostgreSQL",
                    "database_name": db_name,
                    "version": version,
                    "active_connections": conn_count,
                    "pool_size": engine.pool.size() if hasattr(engine.pool, 'size') else None,
                    "checked_out_connections": engine.pool.checkedout() if hasattr(engine.pool, 'checkedout') else None,
                }
            elif is_sqlite:
                # SQLite-specific queries
                version_result = connection.execute(text("SELECT sqlite_version()"))
                version = version_result.scalar()
                
                # Extract database path from URL
                db_path = settings.DATABASE_URL.replace("sqlite:///", "")
                
                return {
                    "database_type": "SQLite",
                    "database_path": db_path,
                    "version": version,
                    "pool_size": None,  # SQLite uses StaticPool
                    "checked_out_connections": None,
                }
            else:
                return {
                    "database_type": "Unknown",
                    "database_url": settings.DATABASE_URL.split("@")[-1] if "@" in settings.DATABASE_URL else "N/A",
                }
    except Exception as e:
        logger.error(f"Failed to get database info: {e}")
        return {"error": str(e), "database_type": "Unknown"}


def test_connection() -> Dict[str, Any]:
    """
    Test database connection and return status.
    
    Returns:
        Dictionary with connection status and latency
    """
    import time
    
    try:
        start_time = time.time()
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        latency = (time.time() - start_time) * 1000  # Convert to milliseconds
        
        pool_status = {}
        if hasattr(engine.pool, 'size'):
            pool_status = {
                "size": engine.pool.size(),
                "checked_in": engine.pool.checkedin() if hasattr(engine.pool, 'checkedin') else None,
                "checked_out": engine.pool.checkedout() if hasattr(engine.pool, 'checkedout') else None,
                "overflow": engine.pool.overflow() if hasattr(engine.pool, 'overflow') else None,
            }
        
        return {
            "status": "connected",
            "latency_ms": round(latency, 2),
            "pool_status": pool_status if pool_status else None
        }
    except Exception as e:
        logger.error(f"Connection test failed: {e}")
        return {
            "status": "disconnected",
            "error": str(e)
        }


def vacuum_analyze_table(table_name: str) -> bool:
    """
    Run VACUUM ANALYZE on a specific table (PostgreSQL) or ANALYZE (SQLite).
    Useful for maintenance and performance optimization.
    
    Args:
        table_name: Name of the table to vacuum/analyze
        
    Returns:
        True if successful, False otherwise
    """
    try:
        with engine.connect() as connection:
            if is_postgresql:
                # PostgreSQL: VACUUM ANALYZE
                connection.execute(text(f"VACUUM ANALYZE {table_name}"))
                connection.commit()
                logger.info(f"VACUUM ANALYZE completed for table: {table_name}")
            elif is_sqlite:
                # SQLite: ANALYZE
                connection.execute(text(f"ANALYZE {table_name}"))
                connection.commit()
                logger.info(f"ANALYZE completed for table: {table_name}")
            else:
                logger.warning(f"Vacuum/analyze not supported for this database type")
                return False
        return True
    except Exception as e:
        logger.error(f"Failed to vacuum/analyze table {table_name}: {e}")
        return False
