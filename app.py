"""Math Fundamentals - Home Dashboard for 5th Graders."""
import streamlit as st
from utils.state import init_state
from utils.gamification import get_level_info
from utils.ui_helpers import inject_css, render_sidebar, TOPIC_INFO

st.set_page_config(
    page_title="Math Fundamentals",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_state()
inject_css()
render_sidebar()

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown("""
<div class="big-header">🧮 Math Fundamentals</div>
""", unsafe_allow_html=True)

if st.session_state.name_set:
    st.markdown(f"<h3 style='text-align: center;'>Welcome back, {st.session_state.player_name}! Ready to practice?</h3>",
                unsafe_allow_html=True)
else:
    st.markdown("<h3 style='text-align: center;'>Welcome! Enter your name in the sidebar to get started!</h3>",
                unsafe_allow_html=True)

st.markdown("")

# ---------------------------------------------------------------------------
# Quick stats bar
# ---------------------------------------------------------------------------
if st.session_state.total_problems_attempted > 0:
    info = get_level_info()
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="stat-card">
            <h3>⭐ Level {info['level']}</h3>
            <p>{info['title']}</p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="stat-card">
            <h3>✅ {st.session_state.total_problems_solved}</h3>
            <p>Problems Solved</p>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="stat-card">
            <h3>🔥 {st.session_state.current_streak}</h3>
            <p>Current Streak</p>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
        <div class="stat-card">
            <h3>🏆 {len(st.session_state.badges)}</h3>
            <p>Badges Earned</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("")

# ---------------------------------------------------------------------------
# Topic cards
# ---------------------------------------------------------------------------
st.markdown("## Choose a Topic")

descriptions = {
    "fractions": "Learn to convert improper fractions to mixed numbers. Pizza math!",
    "lcm": "Find the Least Common Multiple of numbers. When do things sync up?",
    "gcf": "Find the Greatest Common Factor. Share things equally!",
    "division": "Master long division step by step. Divide and conquer!",
}

cols = st.columns(4)
for i, (topic_key, topic_info) in enumerate(TOPIC_INFO.items()):
    stats = st.session_state.topic_stats[topic_key]
    accuracy = int((stats["correct"] / stats["attempted"] * 100)) if stats["attempted"] > 0 else 0
    diff_labels = {1: "Easy", 2: "Medium", 3: "Hard", 4: "Expert", 5: "Master"}

    with cols[i]:
        st.markdown(f"""
        <div class="topic-card" style="border-left-color: {topic_info['color']};">
            <div style="font-size: 3em;">{topic_info['icon']}</div>
            <h3>{topic_info['name']}</h3>
            <p style="font-size: 14px; color: #666;">{descriptions[topic_key]}</p>
            <p style="font-size: 13px; margin-top: 8px;">
                <strong>{stats['correct']}</strong> solved &bull;
                <strong>{accuracy}%</strong> accuracy<br>
                Difficulty: {diff_labels[stats['difficulty']]}
            </p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("")
st.markdown("*Use the sidebar to navigate to a topic, Quiz Mode, or My Progress.*")

# ---------------------------------------------------------------------------
# Quick links
# ---------------------------------------------------------------------------
st.markdown("---")
st.markdown("## Quick Actions")

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""
    <div class="stat-card">
        <h3>📝 Quiz Mode</h3>
        <p>Test yourself across all topics!</p>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="stat-card">
        <h3>📊 My Progress</h3>
        <p>See your badges, stats, and history.</p>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown(f"""
    <div class="stat-card">
        <h3>🏅 Badges</h3>
        <p>{len(st.session_state.badges)} of 19 earned — collect them all!</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("")
st.markdown("---")
st.caption("Math Fundamentals for 5th Grade | Built with Streamlit")
