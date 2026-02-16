"""GCF (Greatest Common Factor) - Learn, Practice, Challenge."""
import streamlit as st
from utils.state import init_state
from utils.problems import generate_problem, generate_problem_set
from utils.adaptive import record_attempt, get_difficulty
from utils.gamification import award_points, check_badges
from utils.ui_helpers import (
    inject_css, render_sidebar, get_encouragement, get_streak_message,
    show_badge_notification, show_difficulty_indicator, TOPIC_INFO,
)

TOPIC = "gcf"
INFO = TOPIC_INFO[TOPIC]

st.set_page_config(page_title=f"{INFO['name']} - Math Fundamentals", page_icon=INFO["icon"], layout="wide")
init_state()
inject_css()
render_sidebar()

st.session_state.topics_explored.add(TOPIC)

st.markdown(f"# {INFO['icon']} {INFO['name']} (Greatest Common Factor)")

tab_learn, tab_practice, tab_challenge = st.tabs(["📖 Learn", "✏️ Practice", "🏆 Challenge"])

# ---------------------------------------------------------------------------
# LEARN TAB
# ---------------------------------------------------------------------------
with tab_learn:
    st.markdown("## What is the GCF?")
    st.markdown("""
    The **Greatest Common Factor (GCF)** of two numbers is the **biggest number
    that divides evenly into both** of them.

    It's also called the **Greatest Common Divisor (GCD)**.

    ### How to Find the GCF

    **Method: List All Factors**

    Let's find the GCF of **12** and **18**:
    """)

    st.markdown("""
    <div class="step-box">
    <strong>Step 1:</strong> List all factors of 12:<br>
    1, 2, 3, 4, <strong>6</strong>, 12
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Step 2:</strong> List all factors of 18:<br>
    1, 2, 3, <strong>6</strong>, 9, 18
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Step 3:</strong> Find the <strong>biggest</strong> number in both lists.<br>
    Common factors: 1, 2, 3, <strong>6</strong><br>
    <strong>GCF = 6</strong> 🎉
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Real-World Example")
    st.markdown("""
    You have **24 red marbles** and **36 blue marbles**. You want to put them in
    bags so each bag has the **same number** of red and blue marbles with
    **no marbles left over**.

    - Factors of 24: 1, 2, 3, 4, 6, 8, **12**, 24
    - Factors of 36: 1, 2, 3, 4, 6, 9, **12**, 18, 36
    - GCF = **12**

    You can make **12 bags** with 2 red and 3 blue marbles each! 🔴🔵
    """)

    st.markdown("---")
    st.markdown("### Try It Yourself!")
    st.markdown("Find the GCF of **15** and **20**.")

    with st.expander("Click to see the answer"):
        st.markdown("""
        - Factors of 15: 1, 3, **5**, 15
        - Factors of 20: 1, 2, 4, **5**, 10, 20
        - GCF = **5**
        """)

# ---------------------------------------------------------------------------
# PRACTICE TAB
# ---------------------------------------------------------------------------
with tab_practice:
    show_difficulty_indicator(TOPIC)

    if st.button("New Problem", key="gcf_new"):
        diff = get_difficulty(TOPIC)
        st.session_state.current_problem = generate_problem(TOPIC, diff)
        st.session_state.show_hint = False
        st.session_state.show_steps = False
        st.session_state.answered_current = False
        st.session_state.last_answer_correct = None
        st.rerun()

    problem = st.session_state.current_problem
    if problem is None or problem.get("topic") != TOPIC:
        diff = get_difficulty(TOPIC)
        problem = generate_problem(TOPIC, diff)
        st.session_state.current_problem = problem
        st.session_state.show_hint = False
        st.session_state.show_steps = False
        st.session_state.answered_current = False
        st.session_state.last_answer_correct = None

    st.markdown(f"### {problem['question']}")

    if not st.session_state.answered_current:
        answer = st.number_input("Your Answer:", min_value=1, step=1, key="gcf_answer")

        col_submit, col_hint = st.columns(2)
        with col_submit:
            if st.button("Check Answer", key="gcf_check", type="primary"):
                correct = answer == problem["answer"]
                st.session_state.answered_current = True
                st.session_state.last_answer_correct = correct
                record_attempt(TOPIC, correct)
                if correct:
                    pts = award_points(problem["difficulty"])
                    st.session_state._last_points = pts
                new_badges = check_badges()
                st.session_state._new_badges = new_badges
                st.rerun()

        with col_hint:
            if st.button("Show Hint", key="gcf_hint_btn"):
                st.session_state.show_hint = True

        if st.session_state.show_hint:
            st.markdown(f"""<div class="hint-box">💡 <strong>Hint:</strong> {problem['hint']}</div>""",
                       unsafe_allow_html=True)
    else:
        correct = st.session_state.last_answer_correct
        if correct:
            st.success(f"✅ {get_encouragement(True)}")
            pts = st.session_state.get("_last_points", 0)
            if pts:
                st.info(f"+{pts} points!")
            streak_msg = get_streak_message()
            if streak_msg:
                st.info(streak_msg)
        else:
            st.error(f"❌ {get_encouragement(False)}")
            st.markdown(f"The correct answer is: **{problem['answer']}**")

        new_badges = st.session_state.get("_new_badges", [])
        if new_badges:
            show_badge_notification(new_badges)
            st.session_state._new_badges = []

        if st.button("Show Steps", key="gcf_steps_btn"):
            st.session_state.show_steps = True

        if st.session_state.show_steps:
            st.markdown("### Solution Steps:")
            for i, step in enumerate(problem["steps"], 1):
                st.markdown(f"""<div class="step-box"><strong>Step {i}:</strong> {step}</div>""",
                           unsafe_allow_html=True)

        if st.button("Next Problem →", key="gcf_next", type="primary"):
            diff = get_difficulty(TOPIC)
            st.session_state.current_problem = generate_problem(TOPIC, diff)
            st.session_state.show_hint = False
            st.session_state.show_steps = False
            st.session_state.answered_current = False
            st.session_state.last_answer_correct = None
            st.session_state._last_points = 0
            st.rerun()

# ---------------------------------------------------------------------------
# CHALLENGE TAB
# ---------------------------------------------------------------------------
with tab_challenge:
    st.markdown("### Quick Challenge: 5 Problems!")
    st.markdown("Solve all 5 problems, then see your score.")

    if not st.session_state.challenge_active or st.session_state.get("challenge_topic") != TOPIC:
        if st.button("Start Challenge!", key="gcf_challenge_start", type="primary"):
            diff = get_difficulty(TOPIC)
            problems = generate_problem_set(TOPIC, diff, 5)
            st.session_state.challenge_active = True
            st.session_state.challenge_topic = TOPIC
            st.session_state.challenge_problems = problems
            st.session_state.challenge_answers = [None] * 5
            st.session_state.challenge_submitted = False
            st.rerun()
    else:
        problems = st.session_state.challenge_problems
        if not st.session_state.challenge_submitted:
            for i, prob in enumerate(problems):
                st.markdown(f"---\n**Problem {i+1}:** {prob['question']}")
                val = st.number_input("Answer:", min_value=1, step=1, key=f"ch_gcf_{i}")
                st.session_state.challenge_answers[i] = val

            if st.button("Submit All Answers", key="gcf_ch_submit", type="primary"):
                st.session_state.challenge_submitted = True
                st.rerun()
        else:
            score = 0
            for i, prob in enumerate(problems):
                ans = st.session_state.challenge_answers[i]
                correct = ans == prob["answer"]
                if correct:
                    score += 1
                    st.success(f"**Problem {i+1}:** ✅ Correct!")
                else:
                    st.error(f"**Problem {i+1}:** ❌ Your answer: {ans} | Correct: {prob['answer']}")
                record_attempt(TOPIC, correct)
                if correct:
                    award_points(prob["difficulty"])

            st.markdown(f"## Score: {score}/5")
            if score == 5:
                st.balloons()
                st.success("PERFECT SCORE! Amazing! 🌟")
            elif score >= 3:
                st.success("Great job! Keep practicing! 💪")
            else:
                st.info("Keep trying! You'll get better! 📚")

            st.session_state.challenge_history[TOPIC].append({
                "score": score, "total": 5,
                "difficulty": problems[0]["difficulty"],
            })
            new_badges = check_badges()
            if new_badges:
                show_badge_notification(new_badges)

            if st.button("Try Another Challenge", key="gcf_ch_again"):
                st.session_state.challenge_active = False
                st.session_state.challenge_submitted = False
                st.rerun()
