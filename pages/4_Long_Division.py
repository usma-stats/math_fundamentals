"""Long Division - Learn, Practice, Challenge."""
import streamlit as st
from utils.state import init_state
from utils.problems import generate_problem, generate_problem_set
from utils.adaptive import record_attempt, get_difficulty
from utils.gamification import award_points, check_badges
from utils.ui_helpers import (
    inject_css, render_sidebar, get_encouragement, get_streak_message,
    show_badge_notification, show_difficulty_indicator, TOPIC_INFO,
)

TOPIC = "division"
INFO = TOPIC_INFO[TOPIC]

st.set_page_config(page_title=f"{INFO['name']} - Math Fundamentals", page_icon=INFO["icon"], layout="wide")
init_state()
inject_css()
render_sidebar()

st.session_state.topics_explored.add(TOPIC)

st.markdown(f"# {INFO['icon']} {INFO['name']}")

tab_learn, tab_practice, tab_challenge = st.tabs(["📖 Learn", "✏️ Practice", "🏆 Challenge"])

# ---------------------------------------------------------------------------
# LEARN TAB
# ---------------------------------------------------------------------------
with tab_learn:
    st.markdown("## How Does Long Division Work?")
    st.markdown("""
    Long division helps us divide big numbers step by step.
    Remember the steps: **Divide, Multiply, Subtract, Bring Down**!

    ### Let's divide 97 by 4:
    """)

    st.markdown("""
    <div class="step-box">
    <strong>Step 1 - Divide:</strong> How many times does 4 go into 9?<br>
    4 x 2 = 8 ✅ (4 x 3 = 12, too big!)<br>
    Write <strong>2</strong> on top.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Step 2 - Multiply:</strong> 2 x 4 = 8<br>
    Write 8 under the 9.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Step 3 - Subtract:</strong> 9 - 8 = 1
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Step 4 - Bring Down:</strong> Bring down the 7 to make <strong>17</strong>.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Step 5 - Repeat!</strong> How many times does 4 go into 17?<br>
    4 x 4 = 16 ✅<br>
    Write <strong>4</strong> on top. Subtract: 17 - 16 = <strong>1</strong>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="step-box">
    <strong>Result:</strong> 97 ÷ 4 = <strong>24 remainder 1</strong><br>
    Or we can write: 97 ÷ 4 = 24 R 1 🎉
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Real-World Example")
    st.markdown("""
    You have **53 stickers** to share equally among **4 friends**.

    53 ÷ 4 = **13 R 1**

    Each friend gets **13 stickers**, and there's **1 left over**! 🏷️
    """)

    st.markdown("---")
    st.markdown("### Try It Yourself!")
    st.markdown("Divide **85 ÷ 6**. What's the quotient and remainder?")

    with st.expander("Click to see the answer"):
        st.markdown("""
        - 6 goes into 8 → **1** time (6), subtract: 8-6 = 2
        - Bring down 5 → 25
        - 6 goes into 25 → **4** times (24), subtract: 25-24 = 1
        - **85 ÷ 6 = 14 R 1**
        """)

# ---------------------------------------------------------------------------
# PRACTICE TAB
# ---------------------------------------------------------------------------
with tab_practice:
    show_difficulty_indicator(TOPIC)

    if st.button("New Problem", key="div_new"):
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
        col1, col2 = st.columns(2)
        with col1:
            quotient = st.number_input("Quotient (answer):", min_value=0, step=1, key="div_quotient")
        with col2:
            remainder = st.number_input("Remainder:", min_value=0, step=1, key="div_remainder")

        col_submit, col_hint = st.columns(2)
        with col_submit:
            if st.button("Check Answer", key="div_check", type="primary"):
                correct = (
                    quotient == problem["answer_quotient"]
                    and remainder == problem["answer_remainder"]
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
            if st.button("Show Hint", key="div_hint_btn"):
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
            r = problem["answer_remainder"]
            if r > 0:
                st.markdown(f"The correct answer is: **{problem['answer_quotient']} R {r}**")
            else:
                st.markdown(f"The correct answer is: **{problem['answer_quotient']}** (no remainder)")

        new_badges = st.session_state.get("_new_badges", [])
        if new_badges:
            show_badge_notification(new_badges)
            st.session_state._new_badges = []

        if st.button("Show Steps", key="div_steps_btn"):
            st.session_state.show_steps = True

        if st.session_state.show_steps:
            st.markdown("### Solution Steps:")
            for i, step in enumerate(problem["steps"], 1):
                st.markdown(f"""<div class="step-box"><strong>Step {i}:</strong> {step}</div>""",
                           unsafe_allow_html=True)

        if st.button("Next Problem →", key="div_next", type="primary"):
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
        if st.button("Start Challenge!", key="div_challenge_start", type="primary"):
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
                c1, c2 = st.columns(2)
                with c1:
                    q = st.number_input("Quotient:", min_value=0, step=1, key=f"ch_div_q_{i}")
                with c2:
                    r = st.number_input("Remainder:", min_value=0, step=1, key=f"ch_div_r_{i}")
                st.session_state.challenge_answers[i] = (q, r)

            if st.button("Submit All Answers", key="div_ch_submit", type="primary"):
                st.session_state.challenge_submitted = True
                st.rerun()
        else:
            score = 0
            for i, prob in enumerate(problems):
                ans = st.session_state.challenge_answers[i]
                correct = (
                    ans is not None
                    and ans[0] == prob["answer_quotient"]
                    and ans[1] == prob["answer_remainder"]
                )
                if correct:
                    score += 1
                    st.success(f"**Problem {i+1}:** ✅ Correct!")
                else:
                    expected = f"{prob['answer_quotient']} R {prob['answer_remainder']}"
                    st.error(f"**Problem {i+1}:** ❌ Your answer: {ans[0]} R {ans[1]} | Correct: {expected}")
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

            if st.button("Try Another Challenge", key="div_ch_again"):
                st.session_state.challenge_active = False
                st.session_state.challenge_submitted = False
                st.rerun()
