import streamlit as st


def render_chat():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input("Ask your AI Analyst...")

    if prompt:

        # Display user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        # Get response from AI Analyst
        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                result = st.session_state.agent.invoke(
                    {
                        "input": prompt
                    }
                )

                response = result["output"]

                st.markdown(response)

        # Save assistant response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )