
import streamlit as st
from core.db import save_attempt, get_user_stats

QUIZZES = {
    "Python Basics": [
        ("Which keyword defines a function in Python?",
         ["func", "def", "function", "lambda"], 1,
         "The def keyword begins a function definition."),

        ("Which type stores key-value pairs?",
         ["List", "Tuple", "Dictionary", "Set"], 2,
         "A dictionary stores data as key-value pairs."),

        ("What is the output of len('learn')?",
         ["4", "5", "6", "Error"], 1,
         "The word learn contains five characters.")
    ],

    "Computer Science": [
        ("Which component executes instructions?",
         ["CPU", "Monitor", "Keyboard", "Printer"], 0,
         "The CPU processes program instructions."),

        ("Which data structure follows FIFO?",
         ["Stack", "Queue", "Tree", "Graph"], 1,
         "A queue follows First In, First Out."),

        ("Which is an example of an operating system?",
         ["Python", "Linux", "HTML", "SQL"], 1,
         "Linux is an operating system.")
    ],

    "Web Technology": [
        ("What does HTML stand for?",
         ["HyperText Markup Language", "HighText Machine Language",
          "HyperTool Multi Language", "Home Tool Markup Language"], 0,
         "HTML structures content on web pages."),

        ("Which CSS property changes text colour?",
         ["font-style", "background", "color", "text-size"], 2,
         "The CSS color property sets text colour."),

        ("Which protocol is commonly used for secure websites?",
         ["FTP", "HTTP", "HTTPS", "SMTP"], 2,
         "HTTPS encrypts communication using TLS.")
    ]
}


def render_practice(user):

    st.title("🎯 Practice & Quiz")
    st.write("Test your knowledge and track your learning progress.")

    topic = st.selectbox(
        "Choose a topic",
        list(QUIZZES)
    )

    questions = QUIZZES[topic]

    st.markdown("---")
    st.subheader(f"📚 {topic}")
    st.caption(f"Total questions: {len(questions)}")

    with st.form("quiz_form_" + topic):

        answers = []

        for i, (question, options, correct, explanation) in enumerate(questions):

            st.markdown(f"### Question {i + 1}")
            st.write(question)

            answer = st.radio(
                "Choose your answer",
                options,
                key=f"{topic}_{i}",
                index=None
            )

            answers.append(answer)
            st.markdown("---")

        submitted = st.form_submit_button(
            "🚀 Submit Quiz",
            use_container_width=True
        )

    if submitted:

        if any(answer is None for answer in answers):

            st.warning("Please answer all questions before submitting.")

        else:

            score = sum(
                1 for answer, question in zip(answers, questions)
                if answer == question[1][question[2]]
            )

            st.session_state.last_quiz = {
                "topic": topic,
                "score": score,
                "total": len(questions),
                "answers": answers
            }

            if user:
                save_attempt(
                    user["email"],
                    topic,
                    score,
                    len(questions)
                )

    result = st.session_state.get("last_quiz")

    if result and result["topic"] == topic:

        score = result["score"]
        total = result["total"]
        percentage = round(score / total * 100)

        st.markdown("---")
        st.header("🏆 Your Quiz Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Your Score", f"{score}/{total}")
        col2.metric("Accuracy", f"{percentage}%")
        col3.metric("Incorrect", total - score)

        st.progress(percentage / 100)

        if percentage == 100:
            st.success("🌟 Perfect score! Excellent work!")
        elif percentage >= 70:
            st.success("🎉 Great job! You understand this topic well.")
        elif percentage >= 40:
            st.info("👍 Good effort! Keep practising to improve.")
        else:
            st.warning("💪 Don't give up! Review the explanations and try again.")

        st.markdown("---")
        st.header("📝 Answer Review")

        for i, (question, options, correct, explanation) in enumerate(questions):

            selected = result["answers"][i]
            correct_answer = options[correct]

            st.markdown(f"### Question {i + 1}")
            st.write(question)

            if selected == correct_answer:
                st.success(f"✅ Your answer: {selected}")
            else:
                st.error(f"❌ Your answer: {selected}")
                st.info(f"Correct answer: {correct_answer}")

            st.caption("💡 Explanation: " + explanation)

            st.markdown("---")

        if st.button("🔄 Try This Quiz Again", use_container_width=True):

            st.session_state.pop("last_quiz", None)

            for i in range(len(questions)):
                st.session_state.pop(f"{topic}_{i}", None)

            st.rerun()

    if user:

        stats = get_user_stats(user["email"])

        st.markdown("---")
        st.header("📊 Your Learning Progress")

        col1, col2 = st.columns(2)

        col1.metric(
            "Quizzes Completed",
            stats["quizzes"]
        )

        col2.metric(
            "Average Score",
            f'{stats["average"]}%'
        )
