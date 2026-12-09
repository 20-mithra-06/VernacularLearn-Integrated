import os
from pathlib import Path

import streamlit as st
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from core.db import init_db, get_user_stats, get_recent_activity
from core.auth import login, signup
from modules.home import render_home
from modules.translation import render_translation
from modules.assistant import render_assistant
from modules.practice import render_practice
from modules.dashboard import render_dashboard

st.set_page_config(
    page_title="VernacularLearn | Learning Without Language Barriers",
    page_icon="🌐", layout="wide", initial_sidebar_state="collapsed"
)
init_db()

PAGES = ["Home", "Dashboard", "Translate", "AI Assistant", "Practice", "Profile", "Login / Sign Up"]
ICONS = {"Home":"⌂", "Dashboard":"▦", "Translate":"文", "AI Assistant":"✦", "Practice":"◎", "Profile":"◉", "Login / Sign Up":"↗"}

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root{--bg:#070B18;--panel:#0B1530;--card:#101D3A;--blue:#2563EB;--cyan:#38BDF8;--white:#F8FAFC;--muted:#94A3B8;--line:rgba(96,165,250,.18)}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--white)}
.stApp{background:radial-gradient(ellipse at 78% 0%,rgba(37,99,235,.19),transparent 34%),radial-gradient(ellipse at 8% 30%,rgba(56,189,248,.07),transparent 28%),linear-gradient(145deg,#070B18 0%,#091329 55%,#070B18 100%);color:var(--white)}
[data-testid="stHeader"]{background:rgba(7,11,24,.88)}
[data-testid="stAppViewContainer"] .main .block-container{max-width:1320px;padding-top:1.15rem;padding-bottom:3rem}
[data-testid="stSidebar"]{display:none}
[data-testid="stMarkdownContainer"] p,[data-testid="stMarkdownContainer"] li{color:#CBD5E1}
h1,h2,h3,h4{font-family:'Manrope',sans-serif!important;color:#F8FAFC!important;letter-spacing:-.025em}
h1{font-size:clamp(2rem,4vw,3.35rem)!important;font-weight:800!important}
h2{font-size:1.65rem!important;font-weight:750!important}
h3{font-size:1.12rem!important;font-weight:750!important}
.caption,.muted,.stCaption{color:#94A3B8!important}
.vl-brand{font-family:Manrope,sans-serif;font-size:1.16rem;font-weight:800;letter-spacing:-.04em;color:#F8FAFC;padding:.45rem 0}
.vl-brand span{color:#38BDF8}
.vl-kicker{font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;font-weight:800;color:#7DD3FC;margin-bottom:.75rem}
.vl-hero{position:relative;overflow:hidden;padding:clamp(28px,5vw,64px);border:1px solid rgba(96,165,250,.26);border-radius:28px;background:radial-gradient(circle at 85% 20%,rgba(56,189,248,.25),transparent 26%),linear-gradient(120deg,#0B1530 0%,#102B60 58%,#123D83 100%);box-shadow:0 24px 80px rgba(0,0,0,.28),inset 0 1px 0 rgba(255,255,255,.06);margin:1.1rem 0 1.7rem}
.vl-hero h1{max-width:760px;line-height:1.08;margin:.3rem 0 1rem}
.vl-hero p{font-size:1.06rem;line-height:1.75;color:#C6D8F4;max-width:650px}
.vl-card{height:100%;padding:22px;border-radius:20px;background:linear-gradient(145deg,rgba(16,29,58,.94),rgba(11,21,48,.94));border:1px solid rgba(96,165,250,.18);box-shadow:0 12px 35px rgba(0,0,0,.18),inset 0 1px 0 rgba(255,255,255,.035);transition:transform .22s ease,border-color .22s ease,box-shadow .22s ease}
.vl-card:hover{transform:translateY(-4px);border-color:rgba(56,189,248,.52);box-shadow:0 18px 42px rgba(2,132,199,.13)}
.vl-icon{font-size:1.8rem;margin-bottom:.65rem}.vl-card p{color:#94A3B8;line-height:1.65}.vl-metric{font-size:2rem;font-weight:800;color:#7DD3FC;font-family:Manrope,sans-serif}.vl-divider{height:1px;background:linear-gradient(90deg,transparent,rgba(96,165,250,.32),transparent);margin:1.4rem 0}
.stButton>button,.stFormSubmitButton>button{border:1px solid rgba(125,211,252,.2);border-radius:12px;background:linear-gradient(110deg,#2563EB,#0EA5E9);color:#fff;font-weight:750;padding:.62rem 1.05rem;transition:all .2s ease;box-shadow:0 8px 24px rgba(37,99,235,.18)}
.stButton>button:hover,.stFormSubmitButton>button:hover{transform:translateY(-2px);border-color:#7DD3FC;color:#fff;box-shadow:0 12px 28px rgba(37,99,235,.32)}
.stButton>button[kind="secondary"]{background:rgba(16,29,58,.75);border:1px solid rgba(96,165,250,.22);box-shadow:none}
.stTextInput input,.stTextArea textarea,.stSelectbox [data-baseweb="select"]>div,.stNumberInput input{background:#0B1530!important;color:#F8FAFC!important;border:1px solid rgba(96,165,250,.24)!important;border-radius:12px!important}
.stTextInput label,.stTextArea label,.stSelectbox label,.stRadio label,.stCheckbox label{color:#CBD5E1!important}
[data-baseweb="tab-list"]{gap:8px;background:transparent}
[data-baseweb="tab"]{background:#101D3A;border:1px solid rgba(96,165,250,.16);border-radius:10px 10px 0 0;color:#CBD5E1}
[data-baseweb="tab-highlight"]{background:#38BDF8}
[data-testid="stMetric"]{background:linear-gradient(145deg,#101D3A,#0B1530);padding:18px;border-radius:17px;border:1px solid rgba(96,165,250,.18)}
[data-testid="stMetricLabel"]{color:#94A3B8!important}[data-testid="stMetricValue"]{color:#7DD3FC!important}
[data-testid="stChatMessage"]{background:rgba(16,29,58,.72);border:1px solid rgba(96,165,250,.14);border-radius:16px}
[data-testid="stProgressBar"]>div>div{background:linear-gradient(90deg,#2563EB,#38BDF8)}
[data-testid="stAlert"]{background:#101D3A;color:#E2E8F0;border:1px solid rgba(96,165,250,.2)}
hr{border-color:rgba(96,165,250,.18)}
footer{visibility:hidden}
@media(max-width:800px){[data-testid="stAppViewContainer"] .main .block-container{padding-left:1rem;padding-right:1rem}.vl-hero{padding:26px 22px}.vl-card{padding:18px}}
"""
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

if "user" not in st.session_state: st.session_state.user = None
if "page" not in st.session_state: st.session_state.page = "Home"
if "chat" not in st.session_state: st.session_state.chat = []

# Persistent horizontal navigation; no sidebar is used.
nav_left, nav_right = st.columns([1.35, 5.65])
with nav_left:
    st.markdown('<div class="vl-brand">🌐 Vernacular<span>Learn</span></div><div style="font-size:.62rem;letter-spacing:.13em;color:#94A3B8">LEARNING WITHOUT LANGUAGE BARRIERS</div>', unsafe_allow_html=True)
with nav_right:
    nav_cols = st.columns(len(PAGES))
    for col, page in zip(nav_cols, PAGES):
        with col:
            label = f"{ICONS[page]}  {page}"
            if st.button(label, key=f"nav_{page}", type="primary" if st.session_state.page == page else "secondary", use_container_width=True):
                st.session_state.page = page
                st.rerun()
st.markdown('<div class="vl-divider"></div>', unsafe_allow_html=True)

if st.session_state.user:
    user = st.session_state.user
    left, right = st.columns([5,1])
    with left: st.markdown(f"<div style='color:#94A3B8;font-size:.88rem'>Signed in as <b style='color:#E2E8F0'>{user['name']}</b></div>", unsafe_allow_html=True)
    with right:
        if st.button("Log out", key="logout", use_container_width=True):
            st.session_state.user = None
            st.session_state.chat = []
            st.session_state.page = "Home"
            st.rerun()

page = st.session_state.page
if page == "Home":
    render_home()
elif page == "Dashboard":
    if st.session_state.user: render_dashboard(st.session_state.user)
    else:
        st.info("Sign in to view your personal learning dashboard.")
        if st.button("Go to Login / Sign Up"): st.session_state.page="Login / Sign Up"; st.rerun()
elif page == "Translate": render_translation()
elif page == "AI Assistant": render_assistant()
elif page == "Practice": render_practice(st.session_state.user)
elif page == "Profile":
    if st.session_state.user:
        from modules.profile import render_profile
        render_profile(st.session_state.user)
    else:
        st.info("Please sign in to view your profile.")
        if st.button("Go to Login / Sign Up"): st.session_state.page="Login / Sign Up"; st.rerun()
elif page == "Login / Sign Up":
    st.markdown('<div class="vl-kicker">YOUR LEARNING ACCOUNT</div>', unsafe_allow_html=True)
    st.title("Welcome to VernacularLearn")
    st.write("Sign in to continue your learning journey, or create a free account.")
    login_tab, signup_tab = st.tabs(["Log in", "Create account"])
    with login_tab:
        with st.form("login_form"):
            email = st.text_input("Email address", key="auth_login_email")
            password = st.text_input("Password", type="password", key="auth_login_password")
            submitted = st.form_submit_button("Log in", use_container_width=True)
        if submitted:
            account = login(email, password)
            if account:
                st.session_state.user = account; st.session_state.page = "Dashboard"
                st.success("Welcome back!"); st.rerun()
            else: st.error("Email or password is incorrect.")
    with signup_tab:
        with st.form("signup_form"):
            name = st.text_input("Full name", key="auth_signup_name")
            email2 = st.text_input("Email address", key="auth_signup_email")
            password2 = st.text_input("Password (minimum 8 characters)", type="password", key="auth_signup_password")
            confirm = st.text_input("Confirm password", type="password", key="auth_signup_confirm")
            submitted2 = st.form_submit_button("Create account", use_container_width=True)
        if submitted2:
            if password2 != confirm: st.error("Passwords do not match.")
            else:
                ok, message = signup(name, email2, password2)
                if ok: st.success(message)
                else: st.error(message)

st.markdown('<div class="vl-divider"></div><div style="text-align:center;color:#64748B;font-size:.78rem">VERNACULARLEARN · LEARNING WITHOUT LANGUAGE BARRIERS · BUILT FOR ACCESSIBLE LEARNING</div>', unsafe_allow_html=True)
