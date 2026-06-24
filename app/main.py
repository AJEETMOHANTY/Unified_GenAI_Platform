"""
==========================================================================
File: main.py

Project:
--------
Mix - AI Knowledge Intelligence Platform

Purpose:
--------
This is the entry point of the FastAPI backend application.

Responsibilities:
-----------------
1. Create the FastAPI application.
2. Configure project metadata.
3. Register all API routes.
4. Expose the backend to Uvicorn.
5. Provide a health endpoint for testing.

Important:
----------
This file should NEVER contain business logic.

Business logic belongs inside:
- services/
- workflows/
- database/
- api/routes/

Author:
-------
Ajeet
==========================================================================
"""

# ==========================================================================
# Imports
# ==========================================================================

# FastAPI is the web framework that powers our backend.
from fastapi import FastAPI

# Import API routers.
#
# Each router is responsible for one feature of the application.
#
# Meeting Router
from app.api.routes.meeting_routes import router as meeting_router

# YouTube Router
from app.api.routes.youtube_routes import router as youtube_router

# Session Router
#
# (We will create this file in the next step.)
from app.api.routes.session_routes import router as session_router

# Database
from app.database.db import engine
from app.database.models import Base

# ==========================================================================
# Create FastAPI Application
# ==========================================================================

app = FastAPI(
    title="Mix AI Platform",
    description="""
    AI Knowledge Intelligence Platform

    Current Features:
    -----------------
    • Meeting Intelligence
    • YouTube Intelligence

    Future Features:
    ----------------
    • PDF Chat
    • Website Chat
    • Multi-Agent Research
    • Enterprise Knowledge Base
    """,
    version="1.0.0",
)

# Automatically create database tables.
Base.metadata.create_all(bind=engine)

# ==========================================================================
# Register API Routers
# ==========================================================================

# Session Management APIs
#
# Handles:
# - Create Session
# - Get Sessions
# - Delete Session
#
app.include_router(
    session_router,
    prefix="/api/sessions",
    tags=["Sessions"],
)

# Meeting APIs
#
# Handles:
# - Upload Meeting
# - Generate Summary
# - Action Items
#
app.include_router(
    meeting_router,
    prefix="/api/meeting",
    tags=["Meeting"],
)

# YouTube APIs
#
# Handles:
# - Process YouTube URL
# - Video Summary
# - Video Chat
#
app.include_router(
    youtube_router,
    prefix="/api/youtube",
    tags=["YouTube"],
)


# ==========================================================================
# Root Endpoint
# ==========================================================================

@app.get("/")
def root():
    """
    Root endpoint.

    Purpose
    -------
    Used to verify that the backend is running correctly.

    URL
    ---
    GET /

    Returns
    -------
    JSON response.
    """

    return {
        "application": "Mix AI Platform",
        "status": "Running",
        "version": "1.0.0"
    }


# ==========================================================================
# Health Check Endpoint
# ==========================================================================

@app.get("/health")
def health_check():
    """
    Health endpoint.

    Purpose
    -------
    Used by developers, monitoring tools,
    Docker containers, and deployment services
    to check if the backend is alive.
    """

    return {
        "status": "healthy"
    }