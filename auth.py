import sqlite3
import bcrypt


# ---------------- DATABASE CONNECTION ----------------
def connect_db():
    return sqlite3.connect("data/users.db")


# ---------------- REGISTER USER ----------------
def register_user(username, email, password):

    conn = connect_db()
    cursor = conn.cursor()

    # Encrypt password
    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    try:
        cursor.execute(
            """
            INSERT INTO users(username, email, password)
            VALUES (?, ?, ?)
            """,
            (
                username.strip(),
                email.strip().lower(),
                hashed_password
            )
        )

        conn.commit()
        print("User registered successfully!")
        return True

    except sqlite3.IntegrityError as e:
        print("Registration error:", e)
        return False

    finally:
        conn.close()


# ---------------- LOGIN USER ----------------
def login_user(email, password):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, username, password
        FROM users
        WHERE email=?
        """,
        (email.strip().lower(),)
    )

    user = cursor.fetchone()

    print("Database user:", user)

    conn.close()

    if user is None:
        return None

    user_id = user[0]
    username = user[1]
    hashed_password = user[2]

    if bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password
    ):
        return {
            "id": user_id,
            "username": username,
            "email": email.strip().lower()
        }

    return None