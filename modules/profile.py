import streamlit as st
from core.db import get_user_stats, get_recent_activity

def render_profile(user):
    st.markdown('<div class="vl-kicker">YOUR ACCOUNT</div>',unsafe_allow_html=True)
    st.title("Profile")
    st.write("Your VernacularLearn account and learning snapshot.")
    stats=get_user_stats(user["email"])
    a,b=st.columns([1,2])
    with a:
        st.markdown(f'<div class="vl-card" style="text-align:center"><div style="font-size:3.2rem">◉</div><h2>{user["name"]}</h2><p>{user["email"]}</p><span style="color:#7DD3FC">Learner account</span></div>',unsafe_allow_html=True)
    with b:
        st.markdown('<div class="vl-card"><h3>Learning snapshot</h3><p>Your progress is recorded locally in the project SQLite database.</p></div>',unsafe_allow_html=True)
        x,y=st.columns(2); x.metric("Quizzes completed",stats["quizzes"]); y.metric("Average score",f'{stats["average"]}%')
    st.markdown("## Recent activity")
    rows=get_recent_activity(user["email"])
    if rows:
        for row in rows: st.markdown(f'- **{row["action"]}** — {row["detail"] or "Activity recorded"}')
    else: st.info("No activity yet. Start with Translation, AI Assistant or Practice.")
