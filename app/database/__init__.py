"""
Database configuration and session management
"""
from app.database.base import Base, BaseModel, UUIDBaseModel
from app.database.session import (
    engine,
    SessionLocal,
    ScopedSession,
    get_db,
    get_db_context,
    get_scoped_session,
    check_database_connection,
    init_db,
    drop_db
)
from app.database.connection import (
    execute_raw_sql,
    get_database_info,
    test_connection,
    vacuum_analyze_table
)

__all__ = [
    "Base",
    "BaseModel",
    "UUIDBaseModel",
    "engine",
    "SessionLocal",
    "ScopedSession",
    "get_db",
    "get_db_context",
    "get_scoped_session",
    "check_database_connection",
    "init_db",
    "drop_db",
    "execute_raw_sql",
    "get_database_info",
    "test_connection",
    "vacuum_analyze_table",
]