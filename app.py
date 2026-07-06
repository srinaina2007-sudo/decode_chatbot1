import streamlit as st
import database

from prompts import SYSTEM_PROMPT

from components.login import login_page
from components.sidebar import sidebar
from components.welcome import welcome_page
from components.chat import chat_page


# ---------------- Page Config ----------------
st.set_page_config(
    page_title="My AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- Create Database ----------------
database.create_tables()
database.create_chat_table()


# ---------------- Session State Initialization ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

# ⭐ IMPORTANT FIX (your error fix)
if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = None


# ---------------- Login ----------------
if not st.session_state.logged_in:
    login_page()
    st.stop()


# ---------------- Sidebar ----------------
sidebar()


# ---------------- Main UI ----------------
if len(st.session_state.messages) == 1:
    welcome_page()

chat_page()