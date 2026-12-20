import streamlit as st

from app_model.db import connect_database 
from app_model.schema import create_user_table
from app_model.users import login_user, register_user
from app_model.session import init_session, log_in, log_out


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Week 11: Streamlit Dashboard",
    layout="wide",
    page_icon="📊"
)


# --------------------------------------------------
# INITIALISE SESSION
# --------------------------------------------------

init_session()


# --------------------------------------------------
# INITIALISE DATABASE
# --------------------------------------------------

conn = connect_database()

try:
    create_user_table(conn)
finally:
    conn.close()


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

st.title("Week 11: Streamlit Dashboard")


# --------------------------------------------------
# LOGGED-IN VIEW
# --------------------------------------------------

if st.session_state["logged_in"]:

    st.success(
        f"Welcome, {st.session_state['username']}!"
    )

    if st.button("Log out"):
        log_out()
        st.rerun()


# --------------------------------------------------
# LOGGED-OUT VIEW
# --------------------------------------------------

else:

    login_tab, register_tab = st.tabs(
        ["Login", "Register"]
    )


# ----------------------------------------------
# LOGIN
# ----------------------------------------------

    with login_tab:

        st.subheader("Login")

        username = st.text_input(
            "Username",
            key="login_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login"):

            conn = connect_database()

            try:
                success, result = login_user(
                    conn,
                    username,
                    password
                )

                if success:

                    log_in(username, "user")

                    st.success(result)

                    st.rerun()

                else:

                    st.error(result)

            finally:
                conn.close()


    # ----------------------------------------------
    # REGISTER
    # ----------------------------------------------

    with register_tab:

        st.subheader("Create your account")

        new_username = st.text_input(
            "Choose username",
            key="register_username"
        )

        new_password = st.text_input(
            "Choose password",
            type="password",
            key="register_password"
        )

        confirm_password = st.text_input(
            "Confirm password",
            type="password",
            key="confirm_password"
        )

        if st.button("Register"):

            if not new_username.strip():

                st.error("Enter a username.")

            elif len(new_password) < 8:

                st.error(
                    "Password must contain at least 8 characters."
                )

            elif new_password != confirm_password:

                st.error("Passwords do not match.")

            else:

                conn = connect_database()

                try:
                    success, message = register_user(
                        conn,
                        new_username.strip(),
                        new_password
                    )

                    if success:
                        st.success(message)

                    else:
                        st.error(message)

                finally:
                    conn.close()





