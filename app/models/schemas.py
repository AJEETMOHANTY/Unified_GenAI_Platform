"""
==========================================================================
File: schemas.py

Project:
--------
Mix - AI Knowledge Intelligence Platform

Purpose:
--------
Defines Pydantic schemas used for API request
validation and API responses.

Responsibilities:
-----------------
1. Validate incoming API requests.
2. Validate outgoing API responses.
3. Ensure frontend and backend exchange
   correctly structured data.

Important:
----------
These are NOT database tables.

Database tables are defined in:
    app/database/models.py

Author:
-------
Ajeet
==========================================================================
"""

# ==========================================================================
# Imports
# ==========================================================================

from datetime import datetime
from pydantic import BaseModel, Field


# ==========================================================================
# Session Schemas
# ==========================================================================

class SessionCreate(BaseModel):
    """
    Request schema used when creating
    a new chat session.

    Example
    -------
    {
        "title": "Sprint Planning",
        "mode": "meeting"
    }
    """

    title: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Session title shown in sidebar."
    )

    mode: str = Field(
        ...,
        description="meeting or youtube"
    )


class SessionResponse(BaseModel):
    """
    Response returned after creating
    or retrieving a session.
    """

    id: int

    title: str

    mode: str

    created_at: datetime

    class Config:
        from_attributes = True


# ==========================================================================
# Message Schemas
# ==========================================================================

class MessageCreate(BaseModel):
    """
    Request schema for saving a message.
    """

    session_id: int

    role: str

    content: str


class MessageResponse(BaseModel):
    """
    Response schema for chat messages.
    """

    id: int

    session_id: int

    role: str

    content: str

    created_at: datetime

    class Config:
        from_attributes = True