"""
==========================================================================
File: crud.py

Project:
--------
Mix - AI Knowledge Intelligence Platform

Purpose:
--------
Contains all database operations (CRUD).

CRUD =
Create
Read
Update
Delete

Responsibilities:
-----------------
1. Create Sessions
2. Read Sessions
3. Delete Sessions
4. Create Messages
5. Read Messages

Author:
-------
Ajeet
==========================================================================
"""

# ==========================================================================
# Imports
# ==========================================================================

from sqlalchemy.orm import Session

# Import database models
from app.database.models import Session as ChatSession
from app.database.models import Message


# ==========================================================================
# SESSION OPERATIONS
# ==========================================================================

def create_session(
    db: Session,
    title: str,
    mode: str
):
    """
    Create a new chat session.

    Parameters
    ----------
    db : Session
        SQLAlchemy database session.

    title : str
        Sidebar title.

    mode : str
        meeting / youtube

    Returns
    -------
    ChatSession
    """

    new_session = ChatSession(

        title=title,

        mode=mode

    )

    db.add(new_session)

    db.commit()

    db.refresh(new_session)

    return new_session


def get_all_sessions(
    db: Session
):
    """
    Return all chat sessions.

    Ordered from newest to oldest.
    """

    return (
        db.query(ChatSession)
        .order_by(ChatSession.created_at.desc())
        .all()
    )


def get_session_by_id(
    db: Session,
    session_id: int
):
    """
    Return one session.
    """

    return (

        db.query(ChatSession)

        .filter(ChatSession.id == session_id)

        .first()

    )


def delete_session(
    db: Session,
    session_id: int
):
    """
    Delete one session.
    """

    session = get_session_by_id(

        db,

        session_id

    )

    if not session:

        return None

    db.delete(session)

    db.commit()

    return session


# ==========================================================================
# MESSAGE OPERATIONS
# ==========================================================================

def create_message(
    db: Session,
    session_id: int,
    role: str,
    content: str
):
    """
    Store one chat message.
    """

    message = Message(

        session_id=session_id,

        role=role,

        content=content

    )

    db.add(message)

    db.commit()

    db.refresh(message)

    return message


def get_messages_by_session(
    db: Session,
    session_id: int
):
    """
    Return all messages
    of one session.
    """

    return (

        db.query(Message)

        .filter(

            Message.session_id == session_id

        )

        .order_by(

            Message.created_at.asc()

        )

        .all()

    )