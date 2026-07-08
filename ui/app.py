import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

import streamlit as st

from sidebar import render_sidebar
from chat import render_chat
from utils import save_uploaded_files
from ai_analyst import create_ai_analyst
from dashboard import render_dashboard

st.set_page_config(
    page_title="AI Analyst",
    page_icon="🤖",
    layout="wide"
)

# Initialize AI Analyst only once
if "agent" not in st.session_state:

    with st.spinner("Initializing AI Analyst..."):
        st.session_state.agent = create_ai_analyst()


# Sidebar
uploaded_files, clear_chat, process_documents = render_sidebar()


# Clear Chat
if clear_chat:
    st.session_state.messages = []
    st.rerun()


# Save Uploaded Files
if uploaded_files:

    saved_files = save_uploaded_files(uploaded_files)

    st.success(f"✅ {len(saved_files)} file(s) uploaded successfully!")

    with st.expander("📂 Uploaded Files", expanded=True):

        for file in saved_files:
            st.write(f"📄 {file.name}")


# Process Documents
if process_documents:

    with st.spinner("Processing documents..."):

        st.session_state.agent = create_ai_analyst()

    st.success("✅ Documents processed successfully!")


# ===========================
# Main Page
# ===========================

st.title("🤖 AI Analyst")

st.caption(
    "Analyze documents • Compare files • Generate executive reports • Export insights"
)

st.divider()
files_uploaded = len(uploaded_files) if uploaded_files else 0

render_dashboard(files_uploaded)

st.divider()

# Chat
render_chat()