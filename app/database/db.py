"""
==========================================================================
File: db.py

Project:
--------
Mix - AI Knowledge Intelligence Platform

Purpose:
--------
This file creates the connection between our FastAPI application
and the SQLite database.

Responsibilities:
-----------------
1. Create the database engine.
2. Create database sessions.
3. Create the Base class for SQLAlchemy models.

Important:
----------
This file NEVER performs database operations.

Database operations belong inside:
    crud.py

Database table definitions belong inside:
    models.py

Author:
-------
Ajeet
==========================================================================
"""

# ==========================================================================
# Imports
# ==========================================================================

# Creates the database engine (connection)
from sqlalchemy import create_engine

# Used to create database sessions
from sqlalchemy.orm import sessionmaker

# Base class for all database tables
from sqlalchemy.orm import declarative_base


# ==========================================================================
# Database Configuration
# ==========================================================================

# SQLite database location.
#
# "./" means the current project directory.
#
# The database file will automatically be created
# if it doesn't already exist.
DATABASE_URL = "sqlite:///./app/database/sqlite.db"


# ==========================================================================
# Database Engine
# ==========================================================================

# The engine is responsible for communicating
# with the SQLite database.
#
# Think of it as the "connection manager".
engine = create_engine(

    DATABASE_URL,

    # SQLite only allows one thread by default.
    #
    # FastAPI works with multiple threads,
    # so we disable this restriction.
    connect_args={
        "check_same_thread": False
    }
)


# ==========================================================================
# Session Factory
# ==========================================================================

# SessionLocal creates independent database sessions.
#
# Every API request gets its own database session.
#
# This prevents data conflicts between users.
SessionLocal = sessionmaker(

    autocommit=False,

    autoflush=False,

    bind=engine

)


# ==========================================================================
# Base Class
# ==========================================================================

# Every database table in our project
# will inherit from this Base class.
#
# Example:
#
# class Session(Base):
#     ...
#
Base = declarative_base()


# ==========================================================================
# Dependency
# ==========================================================================

def get_db():
    """
    Create a new database session.

    Purpose
    -------
    FastAPI uses this dependency
    whenever an API needs database access.

    Example
    -------
    @router.get("/sessions")
    def get_sessions(db: Session = Depends(get_db)):
        ...

    Returns
    -------
    SQLAlchemy Session
    """

    # Create a new database session
    db = SessionLocal()

    try:
        # Give the session to FastAPI
        yield db

    finally:
        # Always close the session.
        #
        # Prevents memory leaks
        # and keeps connections clean.
        db.close()