import streamlit as st
from auth import init_db, signup_user, login_user
from dashboard import show_dashboard

st.set_page_config(page_title="Student Success AI | Aizaz Khan", page_icon="🎓", layout="wide")
init_db()

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "username" not in st.session_state:
    st.session_state.username = ""

def auth_screen():
    st.title("🎓 Student Success AI")
    st.caption("AI-powered Student Dropout Risk Prediction Dashboard")
    st.markdown("### Welcome")
    tab_login, tab_signup = st.tabs(["Login", "Create account"])
    with tab_login:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
        if submitted:
            ok, message = login_user(username, password)
            if ok:
                st.session_state.authenticated = True
                st.session_state.username = username.strip()
                st.rerun()
            else:
                st.error(message)
    with tab_signup:
        with st.form("signup_form"):
            new_user = st.text_input("Choose username")
            email = st.text_input("Email address")
            new_password = st.text_input("Create password", type="password")
            confirm = st.text_input("Confirm password", type="password")
            submitted = st.form_submit_button("Create account", use_container_width=True)
        if submitted:
            if new_password != confirm:
                st.error("Passwords do not match.")
            else:
                ok, message = signup_user(new_user, email, new_password)
                (st.success if ok else st.error)(message)

if st.session_state.authenticated:
    with st.sidebar:
        st.title("🎓 Student Success AI")
        st.write(f"Signed in as **{st.session_state.username}**")
        page = st.radio("Navigation", ["Overview", "Risk Assessment", "About Project"])
        if st.button("Log out", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.username = ""
            st.rerun()
    show_dashboard(page, st.session_state.username)
else:
    auth_screen()
