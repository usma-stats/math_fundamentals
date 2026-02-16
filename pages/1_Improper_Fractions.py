"""Improper Fractions - Learn, Practice, Challenge."""
import streamlit as st
from utils.state import init_state
from utils.problems import generate_problem, generate_problem_set
from utils.adaptive import record_attempt, get_difficulty
from utils.gamification import award_points, check_badges
from utils.ui_helpers import (
    inject_css, render_sidebar, get_encouragement, get_streak_message,
    show_badge_notification, show_difficulty_indicator, TOPIC_INFO,
)

TOPIC = "fractions"
INFO = TOPIC_INFO[TOPIC]

st.set_page_config(page_title=f"{INFO['name']} - Math Fundamentals", page_icon=INFO["icon"], layout="wide")
init_state()
inject_css()
render_sidebar()

# Track exploration
st.session_state.topics_explored.add(TOPIC)

st.markdown(f"# {INFO['icon']} {INFO['name']}")

tab_learn, tab_practice, tab_challenge = st.tabs(["📖 Learn", "✏️ Practice", "🏆 Challenge"])

# ---------------------------------------------------------------------------
# LEARN TAB
# ---------------------------------------------------------------------------
with tab_learn:
    st.markdown("## What is an Improper Fraction?")
    st.markdown("""
    An **improper fraction** is a fraction where the **numerator** (top number) is
    **bigger than or equal to** the **denominator** (bottom number).

    For example: **7/4**, **11/3**, **9/2**

    ### Why do we convert them?
    Improper fractions are hard to picture. It's easier to say
    *"1 and 3/4 pizzas"* than *"7/4 of a pizza"*!

    ### How to Convert: Step by Step

    Let's convert **11/4** to a mixed number:
    """)

    st.markdown("""
    <div class="step-box">
    <strong>Step 1:</strong> Divide the numerator by the denominator.<br>
    11 ÷ 4 = <strong>2</strong> remainder <strong>3</strong>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Step 2:</strong> The quotient (2) becomes the <strong>whole number</strong>.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Step 3:</strong> The remainder (3) becomes the new <strong>numerator</strong>,
    and the denominator stays the same (4).
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Result:</strong> 11/4 = <strong>2 and 3/4</strong> 🎉
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Real-World Example")
    st.markdown("""
    Imagine you and your friends ordered **11 slices of pizza**, and each whole pizza
    has **4 slices**. How many whole pizzas did you eat?

    11 ÷ 4 = **2 whole pizzas** with **3 slices left over**.
    That's **2 and 3/4 pizzas**! 🍕
    """)

    st.markdown("---")
    st.markdown("### Try It Yourself!")
    st.markdown("Convert **13/5** to a mixed number.")

    with st.expander("Click to see the answer"):
        st.markdown("""
        - 13 ÷ 5 = **2** remainder **3**
        - Whole number: **2**
        - Fraction: **3/5**
        - Answer: **2 and 3/5**
        """)

# ---------------------------------------------------------------------------
# PRACTICE TAB
# ---------------------------------------------------------------------------
with tab_practice:
    show_difficulty_indicator(TOPIC)

    # Generate new problem
    if st.button("New Problem", key="frac_new"):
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
        col1, col2, col3 = st.columns(3)
        with col1:
            whole = st.number_input("Whole number", min_value=0, step=1, key="frac_whole")
        with col2:
            numer = st.number_input("Numerator (top)", min_value=0, step=1, key="frac_numer")
        with col3:
            denom = st.number_input("Denominator (bottom)", min_value=1, step=1, key="frac_denom")

        col_submit, col_hint = st.columns(2)
        with col_submit:
            if st.button("Check Answer", key="frac_check", type="primary"):
                correct = (
                    whole == problem["answer_whole"]
                    and numer == problem["answer_numerator"]
                    and denom == problem["answer_denominator"]
                )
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
            if st.button("Show Hint", key="frac_hint_btn"):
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
            ans = problem
            if ans["answer_numerator"] > 0:
                st.markdown(f"The correct answer is: **{ans['answer_whole']} and {ans['answer_numerator']}/{ans['answer_denominator']}**")
            else:
                st.markdown(f"The correct answer is: **{ans['answer_whole']}**")

        # Show new badges
        new_badges = st.session_state.get("_new_badges", [])
        if new_badges:
            show_badge_notification(new_badges)
            st.session_state._new_badges = []

        if st.button("Show Steps", key="frac_steps_btn"):
            st.session_state.show_steps = True

        if st.session_state.show_steps:
            st.markdown("### Solution Steps:")
            for i, step in enumerate(problem["steps"], 1):
                st.markdown(f"""<div class="step-box"><strong>Step {i}:</strong> {step}</div>""",
                           unsafe_allow_html=True)

        if st.button("Next Problem →", key="frac_next", type="primary"):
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
        if st.button("Start Challenge!", key="frac_challenge_start", type="primary"):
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
                c1, c2, c3 = st.columns(3)
                with c1:
                    w = st.number_input("Whole", min_value=0, step=1, key=f"ch_frac_w_{i}")
                with c2:
                    n = st.number_input("Numerator", min_value=0, step=1, key=f"ch_frac_n_{i}")
                with c3:
                    d = st.number_input("Denominator", min_value=1, step=1, key=f"ch_frac_d_{i}")
                st.session_state.challenge_answers[i] = (w, n, d)

            if st.button("Submit All Answers", key="frac_ch_submit", type="primary"):
                st.session_state.challenge_submitted = True
                st.rerun()
        else:
            score = 0
            for i, prob in enumerate(problems):
                ans = st.session_state.challenge_answers[i]
                correct = (
                    ans is not None
                    and ans[0] == prob["answer_whole"]
                    and ans[1] == prob["answer_numerator"]
                    and ans[2] == prob["answer_denominator"]
                )
                if correct:
                    score += 1
                    st.success(f"**Problem {i+1}:** ✅ Correct!")
                else:
                    expected = f"{prob['answer_whole']} and {prob['answer_numerator']}/{prob['answer_denominator']}" if prob['answer_numerator'] > 0 else str(prob['answer_whole'])
                    st.error(f"**Problem {i+1}:** ❌ Your answer: {ans} | Correct: {expected}")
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

            # Record challenge
            st.session_state.challenge_history[TOPIC].append({
                "score": score, "total": 5,
                "difficulty": problems[0]["difficulty"],
            })
            new_badges = check_badges()
            if new_badges:
                show_badge_notification(new_badges)

            if st.button("Try Another Challenge", key="frac_ch_again"):
                st.session_state.challenge_active = False
                st.session_state.challenge_submitted = False
                st.rerun()
