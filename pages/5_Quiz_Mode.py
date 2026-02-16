"""Cross-topic scored quiz with no feedback during quiz."""
import streamlit as st
from utils.state import init_state
from utils.problems import generate_problem
from utils.adaptive import record_attempt, get_difficulty
from utils.gamification import award_points, check_badges
from utils.ui_helpers import (
    inject_css, render_sidebar, show_badge_notification, TOPIC_INFO,
)
import random

st.set_page_config(page_title="Quiz Mode - Math Fundamentals", page_icon="📝", layout="wide")
init_state()
inject_css()
render_sidebar()

st.markdown("# 📝 Quiz Mode")

TOPIC_LABELS = {
    "fractions": "Improper Fractions 🍕",
    "lcm": "LCM 🔢",
    "gcf": "GCF 🎯",
    "division": "Long Division ✂️",
}

if not st.session_state.quiz_active:
    st.markdown("### Test your skills across multiple topics!")
    st.markdown("No hints or feedback during the quiz — just like a real test. You'll see your results at the end.")

    st.markdown("---")
    st.markdown("**Select topics to include:**")
    selected_topics = []
    cols = st.columns(4)
    for i, (topic_key, topic_label) in enumerate(TOPIC_LABELS.items()):
        with cols[i]:
            if st.checkbox(topic_label, value=True, key=f"quiz_sel_{topic_key}"):
                selected_topics.append(topic_key)

    question_count = st.radio("Number of questions:", [10, 15, 20], horizontal=True)

    if st.button("Start Quiz!", type="primary", key="start_quiz"):
        if not selected_topics:
            st.error("Please select at least one topic!")
        else:
            # Generate problems from selected topics
            problems = []
            per_topic = question_count // len(selected_topics)
            extra = question_count % len(selected_topics)
            for j, topic in enumerate(selected_topics):
                count = per_topic + (1 if j < extra else 0)
                diff = get_difficulty(topic)
                for _ in range(count):
                    problems.append(generate_problem(topic, diff))

            random.shuffle(problems)
            st.session_state.quiz_active = True
            st.session_state.quiz_problems = problems
            st.session_state.quiz_answers = [None] * len(problems)
            st.session_state.quiz_submitted = False
            st.session_state.quiz_topics = selected_topics
            st.rerun()

elif not st.session_state.quiz_submitted:
    # Active quiz - show all problems
    problems = st.session_state.quiz_problems
    total = len(problems)

    st.markdown(f"### Answer all {total} questions, then submit.")
    st.progress(0, text="Complete all questions and click Submit")

    for i, prob in enumerate(problems):
        st.markdown("---")
        topic_info = TOPIC_INFO[prob["topic"]]
        st.markdown(f"**Question {i+1}/{total}** {topic_info['icon']} *{topic_info['name']}*")
        st.markdown(f"**{prob['question']}**")

        if prob["topic"] == "fractions":
            c1, c2, c3 = st.columns(3)
            with c1:
                w = st.number_input("Whole", min_value=0, step=1, key=f"quiz_frac_w_{i}")
            with c2:
                n = st.number_input("Numerator", min_value=0, step=1, key=f"quiz_frac_n_{i}")
            with c3:
                d = st.number_input("Denominator", min_value=1, step=1, key=f"quiz_frac_d_{i}")
            st.session_state.quiz_answers[i] = ("fractions", w, n, d)

        elif prob["topic"] == "division":
            c1, c2 = st.columns(2)
            with c1:
                q = st.number_input("Quotient", min_value=0, step=1, key=f"quiz_div_q_{i}")
            with c2:
                r = st.number_input("Remainder", min_value=0, step=1, key=f"quiz_div_r_{i}")
            st.session_state.quiz_answers[i] = ("division", q, r)

        else:  # lcm or gcf
            val = st.number_input("Your Answer:", min_value=1, step=1, key=f"quiz_num_{i}")
            st.session_state.quiz_answers[i] = ("number", val)

    st.markdown("---")
    if st.button("Submit Quiz", type="primary", key="submit_quiz"):
        st.session_state.quiz_submitted = True
        st.rerun()

else:
    # Show results
    problems = st.session_state.quiz_problems
    answers = st.session_state.quiz_answers
    total = len(problems)
    score = 0
    details = []

    st.markdown("## Quiz Results")
    st.markdown("---")

    for i, prob in enumerate(problems):
        ans = answers[i]
        correct = False

        if prob["topic"] == "fractions" and ans and ans[0] == "fractions":
            correct = (
                ans[1] == prob["answer_whole"]
                and ans[2] == prob["answer_numerator"]
                and ans[3] == prob["answer_denominator"]
            )
            if prob["answer_numerator"] > 0:
                expected_str = f"{prob['answer_whole']} and {prob['answer_numerator']}/{prob['answer_denominator']}"
            else:
                expected_str = str(prob["answer_whole"])
            given_str = f"{ans[1]} and {ans[2]}/{ans[3]}"

        elif prob["topic"] == "division" and ans and ans[0] == "division":
            correct = (
                ans[1] == prob["answer_quotient"]
                and ans[2] == prob["answer_remainder"]
            )
            expected_str = f"{prob['answer_quotient']} R {prob['answer_remainder']}"
            given_str = f"{ans[1]} R {ans[2]}"

        elif ans and ans[0] == "number":
            correct = ans[1] == prob["answer"]
            expected_str = str(prob["answer"])
            given_str = str(ans[1])
        else:
            expected_str = "N/A"
            given_str = "No answer"

        if correct:
            score += 1

        topic_info = TOPIC_INFO[prob["topic"]]
        icon = "✅" if correct else "❌"
        st.markdown(f"**{icon} Question {i+1}** ({topic_info['icon']} {topic_info['name']})")
        st.markdown(f"   {prob['question']}")
        if correct:
            st.markdown(f"   Your answer: **{given_str}** - Correct!")
        else:
            st.markdown(f"   Your answer: **{given_str}** | Correct answer: **{expected_str}**")

        # Record in adaptive system
        record_attempt(prob["topic"], correct)
        if correct:
            award_points(prob["difficulty"])

        details.append({"question": prob["question"], "correct": correct, "topic": prob["topic"]})

    st.markdown("---")
    pct = int((score / total) * 100) if total > 0 else 0
    st.markdown(f"## Final Score: {score}/{total} ({pct}%)")

    if score == total:
        st.balloons()
        st.success("PERFECT SCORE! You're a math genius! 🏆🌟")
        # Bonus points for perfect quiz
        bonus = total * 5
        st.session_state.total_points += bonus
        st.info(f"+{bonus} bonus points for a perfect score!")
    elif pct >= 80:
        st.success("Excellent work! You really know your stuff! 💪")
    elif pct >= 60:
        st.info("Good effort! Keep practicing to improve! 📚")
    else:
        st.info("Don't give up! Review the topics and try again! 🌱")

    # Completion bonus
    completion_bonus = total * 2
    st.session_state.total_points += completion_bonus
    st.info(f"+{completion_bonus} points for completing the quiz!")

    # Save quiz result
    st.session_state.quiz_history.append({
        "score": score,
        "total": total,
        "topics": st.session_state.quiz_topics,
        "details": details,
    })

    new_badges = check_badges()
    if new_badges:
        show_badge_notification(new_badges)

    if st.button("Take Another Quiz", key="quiz_again", type="primary"):
        st.session_state.quiz_active = False
        st.session_state.quiz_submitted = False
        st.session_state.quiz_problems = []
        st.session_state.quiz_answers = []
        st.rerun()
