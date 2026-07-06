import sqlite3
import json
import streamlit as st

from services.title_generator import generate_title


# -----------------------------
# DB CONNECTION
# -----------------------------
def connect_db():
    return sqlite3.connect("data/users.db")


# -----------------------------
# SAVE CHAT (CREATE / UPDATE)
# -----------------------------
def save_chat(username, messages):

    conn = connect_db()
    cursor = conn.cursor()

    title = "New Chat"

    # Generate title from last user message
    if messages:
        for msg in reversed(messages):
            if msg["role"] == "user":
                title = generate_title(msg["content"])
                break

    conversation = json.dumps(messages)

    current_chat_id = st.session_state.get("current_chat_id")

    # UPDATE EXISTING CHAT
    if current_chat_id:

        cursor.execute("""
            UPDATE chats
            SET title = ?, conversation = ?
            WHERE id = ?
        """, (title, conversation, current_chat_id))

    # CREATE NEW CHAT
    else:

        cursor.execute("""
            INSERT INTO chats(username, title, conversation)
            VALUES (?, ?, ?)
        """, (username, title, conversation))

        st.session_state.current_chat_id = cursor.lastrowid

    conn.commit()
    conn.close()


# -----------------------------
# LOAD CHAT HISTORY (SIDEBAR LIST)
# -----------------------------
def load_chat_history(username):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title
        FROM chats
        WHERE username = ?
        ORDER BY created_at DESC
    """, (username,))

    rows = cursor.fetchall()

    conn.close()
    return rows


# -----------------------------
# LOAD SINGLE CHAT
# -----------------------------
def load_chat(chat_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT conversation
        FROM chats
        WHERE id = ?
    """, (chat_id,))

    row = cursor.fetchone()

    conn.close()

    if row:
        return json.loads(row[0])

    return []


# -----------------------------
# GET RECENT CHATS
# -----------------------------
def get_recent_chats(username):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, created_at
        FROM chats
        WHERE username = ?
        ORDER BY created_at DESC
    """, (username,))

    chats = cursor.fetchall()

    conn.close()
    return chats


# -----------------------------
# DELETE CHAT
# -----------------------------
def delete_chat(chat_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM chats
        WHERE id = ?
    """, (chat_id,))

    conn.commit()
    conn.close()