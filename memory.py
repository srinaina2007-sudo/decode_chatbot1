import sqlite3
import json


def connect_db():
    return sqlite3.connect("data/users.db")


def save_chat(username, messages):

    conn = connect_db()
    cursor = conn.cursor()

    title = "New Chat"

    for msg in messages:
        if msg["role"] == "user":
            title = msg["content"][:40]
            break

    cursor.execute(
        """
        INSERT INTO chats
        (username,title,conversation)
        VALUES(?,?,?)
        """,
        (
            username,
            title,
            json.dumps(messages)
        )
    )

    conn.commit()
    conn.close()


def load_chats(username):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id,title
        FROM chats
        WHERE username=?
        ORDER BY id DESC
        """,
        (username,)
    )

    chats = cursor.fetchall()

    conn.close()

    return chats