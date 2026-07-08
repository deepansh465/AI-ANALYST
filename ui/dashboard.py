import streamlit as st


def render_dashboard(files_uploaded: int):

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="📂 Files Uploaded",
            value=files_uploaded
        )

    with col2:
        st.metric(
            label="📊 Datasets",
            value="--"
        )

    with col3:
        st.metric(
            label="🤖 AI Status",
            value="Ready"
        )