"""
==============================================================================
File: streamlit_app.py

Project
-------
Mix - AI Knowledge Intelligence Platform

Purpose
-------
Main entry point of the Streamlit frontend.

Responsibilities
----------------
1. Configure Streamlit page.
2. Display sidebar.
3. Allow workspace selection.
4. Display session history.
5. Display chatbot area.
6. Display details panel.
7. Communicate with FastAPI backend.

Author
------
Ajeet
==============================================================================
"""

# =============================================================================
# Imports
# =============================================================================

import streamlit as st

# =============================================================================
# Page Configuration
# =============================================================================

st.set_page_config(
    page_title="Mix AI Platform",
    page_icon="🤖",
    layout="wide",
)

# =============================================================================
# Session State Initialization
# =============================================================================

# Store currently selected workspace
if "workspace" not in st.session_state:
    st.session_state.workspace = "Meeting"

# Store currently selected session
if "current_session" not in st.session_state:
    st.session_state.current_session = None

# =============================================================================
# Sidebar
# =============================================================================

with st.sidebar:

    st.title("🤖 Mix AI Platform")

    st.markdown("---")

    st.subheader("Workspaces")

    workspace = st.radio(

        label="",

        options=["Meeting", "YouTube"],

        index=0,

        key="workspace"

    )

    st.markdown("---")

    st.subheader("Recent Sessions")

    #
    # Later these sessions will come
    # from SQLite using FastAPI.
    #
    st.button("📄 Sprint Planning")

    st.button("📄 Product Meeting")

    st.button("📄 Weekly Standup")

    st.markdown("---")

    if workspace == "Meeting":

        st.button("➕ New Meeting")

    else:

        st.button("➕ New Video Session")

# =============================================================================
# Main Layout
# =============================================================================

left_column, right_column = st.columns([2, 1])

# =============================================================================
# Left Column
# =============================================================================

with left_column:

    st.header(f"{workspace} Workspace")

    st.markdown("---")

    st.subheader("Chat")

    #
    # Placeholder chat.
    #
    st.chat_message("assistant").write(

        "Hello! 👋\n\n"
        "Welcome to the Mix AI Platform."

    )

    prompt = st.chat_input("Ask something...")

    if prompt:

        st.chat_message("user").write(prompt)

# =============================================================================
# Right Column
# =============================================================================

with right_column:

    st.header("Details")

    st.markdown("---")

    if workspace == "Meeting":

        st.subheader("Meeting Summary")

        st.info("Meeting summary will appear here.")

        st.subheader("Action Items")

        st.info("Action items will appear here.")

        st.subheader("Transcript")

        st.info("Transcript will appear here.")

    else:

        st.subheader("Video Summary")

        st.info("Video summary will appear here.")

        st.subheader("Key Topics")

        st.info("Key topics will appear here.")

        st.subheader("Transcript")

        st.info("Transcript will appear here.")