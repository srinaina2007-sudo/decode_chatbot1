import streamlit as st
from datetime import datetime, timedelta

from prompts import SYSTEM_PROMPT

from services.chat_service import (
    get_recent_chats,
    load_chat,
    delete_chat
)


def sidebar():

    with st.sidebar:

        st.title("🤖 My AI")
        st.caption("Personal AI Assistant")

        st.divider()

        st.write(f"👤 **{st.session_state.username}**")

        st.divider()

        # ---------------- NEW CHAT ----------------

        if st.button("➕ New Chat", use_container_width=True):

            st.session_state.messages = [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                }
            ]

            st.session_state.current_chat_id = None
            st.rerun()

        st.divider()

        st.subheader("💬 Recent Chats")

        chats = get_recent_chats(st.session_state.username)

        if chats:

            today = datetime.now().date()
            yesterday = today - timedelta(days=1)

            sections = {
                "Today": [],
                "Yesterday": [],
                "Older": []
            }

            for chat in chats:

                chat_id = chat[0]
                title = chat[1]
                created = chat[2]

                chat_date = datetime.strptime(
                    created,
                    "%Y-%m-%d %H:%M:%S"
                ).date()

                if chat_date == today:
                    sections["Today"].append(chat)

                elif chat_date == yesterday:
                    sections["Yesterday"].append(chat)

                else:
                    sections["Older"].append(chat)

            for group in sections:

                if not sections[group]:
                    continue

                st.caption(group)

                for chat in sections[group]:

                    chat_id = chat[0]
                    title = chat[1]

                    col1, col2 = st.columns([9, 1])

                    with col1:

                        active = (
                            st.session_state.current_chat_id
                            == chat_id
                        )

                        label = f"🟢 {title}" if active else f"💬 {title}"

                        if st.button(
                            label,
                            key=f"chat_{chat_id}",
                            use_container_width=True
                        ):

                            st.session_state.messages = load_chat(chat_id)
                            st.session_state.current_chat_id = chat_id
                            st.rerun()

                    with col2:

                        if st.button(
                            "🗑",
                            key=f"delete_{chat_id}"
                        ):

                            delete_chat(chat_id)

                            if (
                                st.session_state.current_chat_id
                                == chat_id
                            ):

                                st.session_state.messages = [
                                    {
                                        "role": "system",
                                        "content": SYSTEM_PROMPT
                                    }
                                ]

                                st.session_state.current_chat_id = None

                            st.rerun()

                st.write("")

        else:
            st.caption("No chats yet")

        # ---------------- LOGOUT ----------------

        st.divider()

        if st.button("🚪 Logout", use_container_width=True):

            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.user_id = None
            st.session_state.current_chat_id = None

            st.session_state.messages = [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                }
            ]

            st.rerun()