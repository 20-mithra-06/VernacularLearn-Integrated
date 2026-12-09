import streamlit as st

def render_home():
    st.markdown('''<section class="vl-hero"><div class="vl-kicker">🌍 LEARNING WITHOUT LANGUAGE BARRIERS</div><h1>Big ideas. Your language.<br><span style="color:#7DD3FC">Your pace.</span></h1><p>Make learning feel familiar. Translate study material, ask an AI learning assistant, and build confidence through focused practice — all in one learning space.</p></section>''', unsafe_allow_html=True)
    a,b=st.columns([1.05,1])
    with a:
        st.markdown("### A more inclusive way to learn")
        st.write("VernacularLearn brings language support and study tools together, helping you spend less time decoding words and more time understanding ideas.")
        x,y=st.columns(2)
        with x:
            if st.button("Explore learning tools →",use_container_width=True): st.session_state.page="Translate"; st.rerun()
        with y:
            if st.button("Create free account",use_container_width=True): st.session_state.page="Login / Sign Up"; st.rerun()
    with b:
        st.markdown('''<div class="vl-card"><div class="vl-icon">✦</div><div class="vl-kicker">ONE PLATFORM · MANY POSSIBILITIES</div><h2>Understand more.<br>Learn with confidence.</h2><p>Translate concepts · Ask questions · Practise what you learn</p><div class="vl-divider"></div><div style="display:flex;gap:12px;flex-wrap:wrap"><span style="color:#7DD3FC">● Language-first</span><span style="color:#7DD3FC">● AI-assisted</span><span style="color:#7DD3FC">● Progress-aware</span></div></div>''',unsafe_allow_html=True)
    st.markdown("## Everything you need to keep moving")
    cards=[("🌐","Translation Studio","Understand learning material in a language that feels familiar."),("✦","AI Learning Assistant","Ask questions and get clear, structured study explanations."),("◎","Practice & Progress","Try topic-wise quizzes and track your performance.")]
    cols=st.columns(3)
    for col,(icon,title,desc) in zip(cols,cards):
        with col: st.markdown(f'<div class="vl-card"><div class="vl-icon">{icon}</div><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
    st.markdown("## A simple path to better understanding")
    cols=st.columns(3)
    for col,num,title,desc in zip(cols,["01","02","03"],["Choose a tool","Learn your way","Practise and grow"],["Start with a topic or a question.","Use language support and guided explanations.","Check your understanding and follow your progress."]):
        with col: st.markdown(f'<div class="vl-card"><div class="vl-metric">{num}</div><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
