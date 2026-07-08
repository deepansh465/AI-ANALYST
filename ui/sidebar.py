import streamlit as st


def render_sidebar():

    with st.sidebar:

        st.title("🤖 AI Analyst")

        st.divider()

        st.subheader("Upload Documents")

        uploaded_files = st.file_uploader(
            "Choose files",
            type=[
                "pdf",
                "csv",
                "xlsx",
                "xls",
                "docx",
                "txt"
            ],
            accept_multiple_files=True
        )

        st.divider()

        st.subheader("Actions")

        clear_chat = st.button("🗑️ Clear Chat")
        process_documents = st.button("🚀 Process Documents")

        return uploaded_files, clear_chat, process_documents