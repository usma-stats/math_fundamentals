"""Progress dashboard - Badge gallery, stats, history."""
import streamlit as st
from utils.state import init_state
from utils.gamification import get_level_info, get_badge_defs, LEVEL_TITLES
from utils.ui_helpers import inject_css, render_sidebar, TOPIC_INFO

st.set_page_config(page_title="My Progress - Math Fundamentals", page_icon="📊", layout="wide")
init_state()
inject_css()
render_sidebar()

st.markdown("# 📊 My Progress")

# ---------------------------------------------------------------------------
# Overview stats
# ---------------------------------------------------------------------------
st.markdown("## Overview")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
    <div class="stat-card">
        <h2>{st.session_state.total_problems_solved}</h2>
        <p>Problems Solved</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    attempted = st.session_state.total_problems_attempted
    accuracy = int((st.session_state.total_problems_solved / attempted * 100)) if attempted > 0 else 0
    st.markdown(f"""
    <div class="stat-card">
        <h2>{accuracy}%</h2>
        <p>Accuracy</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div class="stat-card">
        <h2>{st.session_state.best_streak}</h2>
        <p>Best Streak</p>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown(f"""
    <div class="stat-card">
        <h2>{st.session_state.total_points}</h2>
        <p>Total Points</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Level progress
# ---------------------------------------------------------------------------
st.markdown("---")
st.markdown("## Level Progress")

info = get_level_info()
st.markdown(f"### Level {info['level']} - {info['title']}")

pct = int(info["progress_pct"] * 100)
st.markdown(f"""
<div class="xp-bar-container" style="height: 30px;">
    <div class="xp-bar-fill" style="width: {pct}%; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;">
        {pct}%
    </div>
</div>
""", unsafe_allow_html=True)

if info["is_max"]:
    st.markdown(f"**MAX LEVEL REACHED!** Total XP: {info['total_xp']}")
else:
    st.markdown(f"{info['xp_into_level']} / {info['xp_needed']} XP to Level {info['level'] + 1} ({LEVEL_TITLES[info['level'] + 1]})")

# ---------------------------------------------------------------------------
# Topic breakdown
# ---------------------------------------------------------------------------
st.markdown("---")
st.markdown("## Topic Progress")

cols = st.columns(4)
for i, (topic_key, topic_info) in enumerate(TOPIC_INFO.items()):
    stats = st.session_state.topic_stats[topic_key]
    with cols[i]:
        topic_accuracy = int((stats["correct"] / stats["attempted"] * 100)) if stats["attempted"] > 0 else 0
        diff = stats["difficulty"]
        diff_labels = {1: "Easy", 2: "Medium", 3: "Hard", 4: "Expert", 5: "Master"}
        st.markdown(f"""
        <div class="stat-card" style="border-left: 4px solid {topic_info['color']};">
            <h3>{topic_info['icon']} {topic_info['name']}</h3>
            <p><strong>{stats['correct']}</strong> / {stats['attempted']} correct</p>
            <p>Accuracy: <strong>{topic_accuracy}%</strong></p>
            <p>Difficulty: <strong>{diff_labels[diff]}</strong> ({diff}/5)</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Badge gallery
# ---------------------------------------------------------------------------
st.markdown("---")
st.markdown(f"## Badge Gallery ({len(st.session_state.badges)}/19)")

all_badges = get_badge_defs()
earned_ids = {b["id"] for b in st.session_state.badges}

# Show earned badges first
cols_per_row = 4
earned_badges = [b for b in all_badges if b["id"] in earned_ids]
locked_badges = [b for b in all_badges if b["id"] not in earned_ids]

if earned_badges:
    st.markdown("### Earned")
    for row_start in range(0, len(earned_badges), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, badge in enumerate(earned_badges[row_start:row_start + cols_per_row]):
            with cols[j]:
                st.markdown(f"""
                <div class="badge-card">
                    <div style="font-size: 2.5em;">{badge['icon']}</div>
                    <strong>{badge['name']}</strong><br>
                    <small>{badge['description']}</small>
                </div>
                """, unsafe_allow_html=True)

if locked_badges:
    st.markdown("### Locked")
    for row_start in range(0, len(locked_badges), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, badge in enumerate(locked_badges[row_start:row_start + cols_per_row]):
            with cols[j]:
                st.markdown(f"""
                <div class="badge-card badge-locked">
                    <div style="font-size: 2.5em;">🔒</div>
                    <strong>???</strong><br>
                    <small>{badge['description']}</small>
                </div>
                """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Quiz history
# ---------------------------------------------------------------------------
st.markdown("---")
st.markdown("## Quiz History")

if st.session_state.quiz_history:
    for i, quiz in enumerate(reversed(st.session_state.quiz_history), 1):
        pct = int((quiz["score"] / quiz["total"]) * 100) if quiz["total"] > 0 else 0
        topics_str = ", ".join(TOPIC_INFO[t]["name"] for t in quiz.get("topics", []))
        icon = "🏆" if pct == 100 else ("⭐" if pct >= 80 else "📝")
        st.markdown(f"{icon} **Quiz {i}:** {quiz['score']}/{quiz['total']} ({pct}%) — Topics: {topics_str}")
else:
    st.markdown("*No quizzes completed yet. Head to Quiz Mode to take one!*")

# ---------------------------------------------------------------------------
# Challenge history
# ---------------------------------------------------------------------------
st.markdown("---")
st.markdown("## Challenge History")

any_challenges = False
for topic_key, challenges in st.session_state.challenge_history.items():
    if challenges:
        any_challenges = True
        topic_info = TOPIC_INFO[topic_key]
        st.markdown(f"### {topic_info['icon']} {topic_info['name']}")
        for i, ch in enumerate(reversed(challenges), 1):
            pct = int((ch["score"] / ch["total"]) * 100) if ch["total"] > 0 else 0
            icon = "🏆" if pct == 100 else ("⭐" if pct >= 60 else "📝")
            diff_labels = {1: "Easy", 2: "Medium", 3: "Hard", 4: "Expert", 5: "Master"}
            dl = diff_labels.get(ch.get("difficulty", 1), "?")
            st.markdown(f"  {icon} Challenge {i}: {ch['score']}/{ch['total']} ({pct}%) — Difficulty: {dl}")

if not any_challenges:
    st.markdown("*No challenges completed yet. Try one from any topic page!*")
