
import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import user_exists, login_user, register_user

st.set_page_config(page_title="CST1510", layout="wide")

init_session()

conn = connect_database()
create_user_table(conn)

st.title("Database")

if st.session_state["logged_in"]:
    st.success(
        f"You are logged in as {st.session_state['username']}."
    )
    st.write(
        "This is a Ai database that has data under Data science,Cyber security and IT and comes with a Chatbot"
    )

    if st.button("Log out"):
        log_out()
        st.rerun()

else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    # LOGIN TAB
    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")

        if submitted:
            ok, message = login_user(username, password)

            if ok:
                user = user_exists(username.strip())

                if user:
                    log_in(username.strip(),"user")
                    st.rerun()
                else:
                    st.error("User does not exist.")
            else:
                st.error(message)
    # REGISTER TAB
    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input(
                "Choose a password (8+ characters)",
                type="password"
            )
            confirm = st.text_input(
                "Confirm password",
                type="password"
            )
            registered = st.form_submit_button("Register")

        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(
                    new_name, new_password
                )

                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()
