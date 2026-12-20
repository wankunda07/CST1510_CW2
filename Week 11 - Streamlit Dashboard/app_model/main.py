import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

st.set_page_config(page_title="CST1510 CW2", layout="wide")
init_session()

conn = connect_database("DATA/app.db")
create_user_table(conn)

st.title("CST1510 Data App")

if st.session_state["logged_in"]:
    st.success(f"Welcome back, {st.session_state['username']}!")

    if st.button("Log out"):
        log_out()
        st.rerun()

else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])
    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")

            if submitted:
                ok, message = login_user(conn, username, password)

                if ok:
                    user = get_user(conn, username)
                    log_in(user[1], user[3])
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)

    with register_tab:
        with st.form("register_form"):
            username = st.text_input("Choose username")
            password = st.text_input("Choose password", type="password")
            confirm_password = st.text_input("Confirm password", type="password")
            submitted = st.form_submit_button("Register")

            if submitted:
                if password != confirm_password:
                    st.error("Passwords do not match")
                else:
                    ok, message = register_user(conn, username, password)

                    if ok:
                        st.success(message)
                    else:
                        st.error(message)