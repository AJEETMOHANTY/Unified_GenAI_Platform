"""
==========================================================================
File: session_routes.py

Project:
--------
Mix - AI Knowledge Intelligence Platform

Purpose:
--------
Provides REST APIs for session management.

Responsibilities:
-----------------
1. Create sessions
2. Get all sessions
3. Get one session
4. Delete sessions

Author:
-------
Ajeet
==========================================================================
"""

# ==========================================================================
# Imports
# ==========================================================================

from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

# Database
from app.database.db import get_db
from app.database import crud

# Schemas
from app.models.schemas import (
    SessionCreate,
    SessionResponse
)

# ==========================================================================
# Router
# ==========================================================================

router = APIRouter()

# ==========================================================================
# Create Session
# ==========================================================================

@router.post(
    "/",
    response_model=SessionResponse,
    status_code=201
)
def create_new_session(
    session: SessionCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new chat session.

    Example Request
    ----------------
    {
        "title": "Sprint Planning",
        "mode": "meeting"
    }
    """

    return crud.create_session(
        db=db,
        title=session.title,
        mode=session.mode
    )

# ==========================================================================
# Get All Sessions
# ==========================================================================

@router.get(
    "/",
    response_model=List[SessionResponse]
)
def get_sessions(
    db: Session = Depends(get_db)
):
    """
    Return all sessions.

    Ordered from newest to oldest.
    """

    return crud.get_all_sessions(db)

# ==========================================================================
# Get One Session
# ==========================================================================

@router.get(
    "/{session_id}",
    response_model=SessionResponse
)
def get_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    """
    Return one session by ID.
    """

    session = crud.get_session_by_id(
        db,
        session_id
    )

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return session

# ==========================================================================
# Delete Session
# ==========================================================================

@router.delete(
    "/{session_id}"
)
def delete_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete one session.
    """

    session = crud.delete_session(
        db,
        session_id
    )

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return {
        "message": "Session deleted successfully."
    }