import streamlit as st


def welcome_page():

    if len(st.session_state.messages) > 1:
        return

    st.markdown(
        """
        <div style="text-align:center;padding-top:40px;padding-bottom:30px;">
            <h1>👋 Welcome to My AI</h1>
            <p style="font-size:18px;color:gray;">
                How can I help you today?
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "💻 Explain Python",
            use_container_width=True
        ):
            st.session_state.example_prompt = (
                "Explain Python in simple words."
            )

        if st.button(
            "📄 Summarize Text",
            use_container_width=True
        ):
            st.session_state.example_prompt = (
                "Summarize this paragraph."
            )

    with col2:

        if st.button(
            "🤖 What is AI?",
            use_container_width=True
        ):
            st.session_state.example_prompt = (
                "What is Artificial Intelligence?"
            )

        if st.button(
            "✍️ Write an Email",
            use_container_width=True
        ):
            st.session_state.example_prompt = (
                "Write a professional leave application."
            )