import streamlit as st
import time

from auth import login_user, register_user


def login_page():

    st.markdown(
        """
        <div style='text-align:center;padding-top:40px;'>

        <h1>🤖 My AI</h1>

        <p style='font-size:20px;color:gray;'>
        Your Personal AI Assistant
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    tab1, tab2 = st.tabs(
        [
            "Login",
            "Create Account"
        ]
    )

    # ---------------- LOGIN ----------------

    with tab1:

        email = st.text_input(
            "Email",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Login",
            use_container_width=True
        ):

            user = login_user(
                email,
                password
            )

            if user:

                st.session_state.logged_in = True
                st.session_state.username = user["username"]
                st.session_state.user_id = user["id"]
                st.session_state.email = user["email"]

                st.success("Login Successful")

                time.sleep(1)

                st.rerun()

            else:

                st.error("Invalid Email or Password")

    # ---------------- SIGNUP ----------------

    with tab2:

        username = st.text_input(
            "Username",
            key="signup_username"
        )

        email = st.text_input(
            "Email",
            key="signup_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )

        if st.button(
            "Create Account",
            use_container_width=True
        ):

            ok = register_user(
                username,
                email,
                password
            )

            if ok:

                st.success(
                    "Account Created Successfully"
                )

            else:

                st.error(
                    "Email already exists"
                )