import streamlit as st
from werkzeug.security import check_password_hash
from db_queries import get_user_by_username


def init_session_state():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user" not in st.session_state:
        st.session_state.user = None

def get_current_user():
    """Return the logged-in user dict from session state."""
    return st.session_state.get("user", None)

def login_user(user):
    st.session_state.logged_in = True
    st.session_state.user = {
        "id": user["id"],
        "username": user["username"],
        "role": user["urole"],
        "fullname": user.get("fullname", user["username"])
    }


def logout_user():
    st.session_state.logged_in = False
    st.session_state.user = None
    st.rerun()


def show_login_page():
    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = get_user_by_username(username)
        if not user:
            st.error("Invalid username or password.")
            return

        if not check_password_hash(user["password_hash"], password):
            st.error("Invalid username or password.")
            return

        login_user(user)
        st.success(f"Welcome, {st.session_state.user['fullname']}!")
        st.rerun()


def require_login():
    if not st.session_state.get("logged_in", False):
        show_login_page()
        return False
    return True


def require_role(roles):
    if not require_login():
        return False
    return st.session_state.user["role"] in roles
