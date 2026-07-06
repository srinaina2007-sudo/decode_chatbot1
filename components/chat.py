import streamlit as st

from services.ai_service import generate_response
from services.chat_service import save_chat


def chat_page():

    # Display previous messages
    for message in st.session_state.messages:

        if message["role"] == "system":
            continue

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Get chat input
    prompt = st.chat_input(
        "Message My AI...",
        key="chat_input"
    )

    # Handle quick action buttons
    if not prompt and "example_prompt" in st.session_state:
        prompt = st.session_state.example_prompt
        del st.session_state.example_prompt

    # Stop if nothing to send
    if not prompt:
        return

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # AI Response
    with st.chat_message("assistant"):

        with st.spinner("🤖 Thinking..."):

            reply = generate_response(
                st.session_state.messages
            )

        st.markdown(reply)

    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": reply
        }
    )

    # Save chat
    save_chat(
        st.session_state.username,
        st.session_state.messages
    )

    st.rerun()