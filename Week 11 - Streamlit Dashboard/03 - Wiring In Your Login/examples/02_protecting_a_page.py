"""
PROTECTING A PAGE
====================
Everything below the login gate is invisible until session_state says
otherwise - the same idea a real multi-page app uses on every page.
Run:  streamlit run 02_protecting_a_page.py
"""

import streamlit as st
from app_model2.session2 import require_login



# --- 1. A fake login toggle, standing in for a real form -----------------
# In your project this becomes Topic 3's example 1 - a real bcrypt check.

if st.sidebar.button("Log in (demo)"):
    st.session_state.logged_in = True
if st.sidebar.button("Log out (demo)"):
    st.session_state.logged_in = False


# --- 2. The gate - nothing past this point renders for a logged-out user ---

require_login()

st.title("Protected Dashboard")
st.write("If you can see this, session_state.logged_in is True.")


# --- 3. In a real multi-page app, every page file starts with this same
# check - each page is its own script, so each one needs its own gate.
# Streamlit's own newer st.login()/st.user (OIDC-based) can do this for you
# against a real identity provider - worth knowing exists, even though this
# module builds the check by hand to actually understand it.


# --- TRY IT ------------------------------------------------------------------
# 1. Run this, click "Log in (demo)", and confirm the dashboard appears.
# 2. Click "Log out (demo)" and confirm st.stop() hides it again.
# 3. Explain, in one sentence, what st.stop() actually does to the rest of
#    the script.

with st.form("register"):
    r_user = st.text_input("Register username")
    r_pass = st.text_input("Register password", type="password")
    r_btn = st.form_submit_button("Register")
with st.form("login"):
    l_user = st.text_input("Login username")
    l_pass = st.text_input("Login password", type="password")
    l_btn = st.form_submit_button("Log in")

if "users" not in st.session_state:
    st.session_state.users = {}

if r_btn:
    st.session_state.users[r_user] = r_pass
    st.success("Registered")

if l_user and st.session_state.users.get(l_user)==l_pass:
    st.session_state.logged_in = True

if st.session_state.get("logged_in"):
    st.success("Protected message: you are logged in")
    st.stop()