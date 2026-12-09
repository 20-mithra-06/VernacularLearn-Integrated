import streamlit as st
from core.db import get_user_stats, get_recent_activity

def render_dashboard(user):
    st.markdown('<div class="vl-kicker">YOUR PERSONAL OVERVIEW</div>',unsafe_allow_html=True)
    st.title(f"Welcome back, {user['name'].split()[0]}.")
    st.write("A clear view of your learning activity and progress.")
    stats=get_user_stats(user["email"])
    a,b,c=st.columns(3)
    a.metric("Quizzes completed",stats["quizzes"])
    b.metric("Average score",f'{stats["average"]}%')
    c.metric("Learning tools","3")
    st.markdown("## Your learning space")
    cols=st.columns(3)
    for col,icon,title,desc in zip(cols,["🌐","✦","◎"],["Translate","AI Assistant","Practice"],["Understand content in your language","Explore concepts with guided AI support","Check your knowledge with quick quizzes"]):
        with col: st.markdown(f'<div class="vl-card"><div class="vl-icon">{icon}</div><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
    st.markdown("## Recent activity")
    rows=get_recent_activity(user["email"])
    if rows:
        for row in rows:
            st.markdown(f'<div class="vl-card" style="padding:14px 18px;margin-bottom:10px"><b>{row["action"]}</b><div style="color:#94A3B8;font-size:.9rem">{row["detail"] or "Activity recorded"}</div><div style="color:#64748B;font-size:.75rem">{row["created_at"][:19].replace("T"," ")}</div></div>',unsafe_allow_html=True)
    else: st.info("Your learning activities will appear here as you use the platform.")
