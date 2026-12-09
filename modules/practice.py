import streamlit as st
from core.db import save_attempt, get_user_stats

QUIZZES={
"Python Basics":[
("Which keyword defines a function in Python?",["func","def","function","lambda"],1,"The `def` keyword begins a function definition."),
("Which type stores key-value pairs?",["List","Tuple","Dictionary","Set"],2,"A dictionary stores data as key-value pairs."),
("What is the output of len('learn')?",["4","5","6","Error"],1,"The word learn contains five characters.")],
"Computer Science":[
("Which component executes instructions?",["CPU","Monitor","Keyboard","Printer"],0,"The CPU processes program instructions."),
("Which data structure follows FIFO?",["Stack","Queue","Tree","Graph"],1,"A queue uses First In, First Out order."),
("Which is an example of an operating system?",["Python","Linux","HTML","SQL"],1,"Linux is an operating system.")],
"Web Technology":[
("What does HTML stand for?",["HyperText Markup Language","HighText Machine Language","HyperTool Multi Language","Home Tool Markup Language"],0,"HTML structures content on web pages."),
("Which CSS property changes text colour?",["font-style","background","color","text-size"],2,"The CSS `color` property sets text colour."),
("Which protocol is commonly used for secure websites?",["FTP","HTTP","HTTPS","SMTP"],2,"HTTPS encrypts communication using TLS.")]
}
def render_practice(user):
    st.title("🎯 Practice & Quiz")
    st.write("Build confidence with short topic-wise quizzes.")
    topic=st.selectbox("Choose a topic",list(QUIZZES))
    questions=QUIZZES[topic]
    with st.form("quiz_form"):
        answers=[]
        for i,(q,opts,correct,explain) in enumerate(questions):
            st.markdown(f"**Q{i+1}. {q}**")
            answers.append(st.radio("Select an answer",opts,key=f"{topic}_{i}",index=None))
        submitted=st.form_submit_button("Submit answers")
    if submitted:
        if any(a is None for a in answers): st.warning("Please answer every question before submitting.")
        else:
            score=sum(1 for a,q in zip(answers,questions) if a==q[1][q[2]])
            st.session_state.last_quiz={"topic":topic,"score":score,"total":len(questions),"answers":answers}
            if user: save_attempt(user["email"],topic,score,len(questions))
    result=st.session_state.get("last_quiz")
    if result and result["topic"]==topic:
        score,total=result["score"],result["total"]
        st.markdown(f'<div class="vl-card"><div class="metric">{score}/{total}</div><h3>{round(score/total*100)}% score</h3><p class="muted">{"Excellent work!" if score==total else "Keep practising. Review the explanations below."}</p></div>',unsafe_allow_html=True)
        for i,(q,opts,correct,explain) in enumerate(questions):
            st.markdown(f"**Q{i+1}. {q}**")
            st.write(f"Correct answer: **{opts[correct]}**")
            st.caption(explain)
    if user:
        stats=get_user_stats(user["email"])
        st.markdown("### Your progress")
        a,b=st.columns(2); a.metric("Quizzes completed",stats["quizzes"]); b.metric("Average score",f'{stats["average"]}%')
