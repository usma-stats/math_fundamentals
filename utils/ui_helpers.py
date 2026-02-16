"""Shared UI widgets, styling, and encouragement messages."""
import random
import streamlit as st
from utils.gamification import get_level_info


# ---------------------------------------------------------------------------
# Encouragement messages
# ---------------------------------------------------------------------------

CORRECT_MESSAGES = [
    "Awesome job! You nailed it!",
    "That's right! You're on fire!",
    "Correct! Keep up the great work!",
    "You got it! Way to go!",
    "Brilliant! That's the right answer!",
    "Amazing! You're a math star!",
    "Perfect! Nothing can stop you!",
    "Yes! You're crushing it!",
    "Fantastic work! Keep going!",
    "Right on! You're doing great!",
]

WRONG_MESSAGES = [
    "Not quite, but you're learning! Try again!",
    "Almost there! Give it another shot!",
    "Keep trying! Mistakes help us grow!",
    "That's not it, but don't give up!",
    "Not this time, but you'll get the next one!",
    "So close! Check the hint and try again!",
    "Don't worry! Every math expert started here!",
]

STREAK_MESSAGES = {
    3: "3 in a row! You're on fire! 🔥",
    5: "5 in a row! Incredible! ⚡",
    10: "10 in a row! You're UNSTOPPABLE! 🌟",
    15: "15 in a row! Are you a math wizard?! 🧙",
    20: "20 in a row! LEGENDARY! 👑",
}


def get_encouragement(correct: bool) -> str:
    if correct:
        return random.choice(CORRECT_MESSAGES)
    return random.choice(WRONG_MESSAGES)


def get_streak_message() -> str | None:
    streak = st.session_state.current_streak
    if streak in STREAK_MESSAGES:
        return STREAK_MESSAGES[streak]
    return None


# ---------------------------------------------------------------------------
# Topic colors and info
# ---------------------------------------------------------------------------

TOPIC_INFO = {
    "fractions": {"name": "Improper Fractions", "icon": "🍕", "color": "#9B59B6"},
    "lcm": {"name": "LCM", "icon": "🔢", "color": "#3498DB"},
    "gcf": {"name": "GCF", "icon": "🎯", "color": "#2ECC71"},
    "division": {"name": "Long Division", "icon": "✂️", "color": "#E67E22"},
}


# ---------------------------------------------------------------------------
# Global CSS
# ---------------------------------------------------------------------------

def inject_css():
    """Inject kid-friendly CSS styles."""
    st.markdown("""
    <style>
        .stApp {
            font-size: 18px;
        }
        .big-header {
            font-size: 2.5em;
            font-weight: bold;
            text-align: center;
            margin-bottom: 0.5em;
        }
        .topic-card {
            background: white;
            border-radius: 16px;
            padding: 24px;
            text-align: center;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            transition: transform 0.2s;
            border-left: 6px solid;
        }
        .topic-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 4px 16px rgba(0,0,0,0.15);
        }
        .stat-card {
            background: white;
            border-radius: 12px;
            padding: 16px;
            text-align: center;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        }
        .badge-card {
            background: white;
            border-radius: 12px;
            padding: 12px;
            text-align: center;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
            margin: 4px;
        }
        .badge-locked {
            opacity: 0.4;
            filter: grayscale(1);
        }
        .difficulty-bar {
            height: 8px;
            border-radius: 4px;
            background: #eee;
            margin-top: 4px;
        }
        .difficulty-fill {
            height: 100%;
            border-radius: 4px;
            background: linear-gradient(90deg, #2ECC71, #F39C12, #E74C3C);
        }
        .step-box {
            background: #f0f7ff;
            border-left: 4px solid #3498DB;
            padding: 12px;
            border-radius: 0 8px 8px 0;
            margin: 8px 0;
            font-size: 16px;
        }
        .hint-box {
            background: #fff9e6;
            border-left: 4px solid #F39C12;
            padding: 12px;
            border-radius: 0 8px 8px 0;
            margin: 8px 0;
        }
        div.stButton > button {
            border-radius: 12px;
            font-size: 16px;
            font-weight: 600;
            padding: 8px 24px;
        }
        .xp-bar-container {
            background: #eee;
            border-radius: 10px;
            height: 20px;
            overflow: hidden;
            margin: 4px 0;
        }
        .xp-bar-fill {
            height: 100%;
            border-radius: 10px;
            background: linear-gradient(90deg, #FF6B35, #FFD166);
            transition: width 0.5s;
        }
    </style>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------

def render_sidebar():
    """Render persistent sidebar with player info."""
    with st.sidebar:
        if st.session_state.name_set:
            st.markdown(f"### Hey, {st.session_state.player_name}! 👋")
        else:
            name = st.text_input("What's your name?", key="name_input")
            if st.button("Let's Go!", key="set_name_btn"):
                if name.strip():
                    st.session_state.player_name = name.strip()
                    st.session_state.name_set = True
                    st.rerun()

        if st.session_state.name_set:
            info = get_level_info()
            st.markdown(f"**Level {info['level']}** - {info['title']}")

            # XP bar
            pct = int(info["progress_pct"] * 100)
            st.markdown(f"""
            <div class="xp-bar-container">
                <div class="xp-bar-fill" style="width: {pct}%"></div>
            </div>
            """, unsafe_allow_html=True)
            if info["is_max"]:
                st.caption(f"MAX LEVEL! Total XP: {info['total_xp']}")
            else:
                st.caption(f"{info['xp_into_level']} / {info['xp_needed']} XP to next level")

            st.markdown(f"**Points:** {st.session_state.total_points}")
            st.markdown(f"**Streak:** {st.session_state.current_streak} 🔥" if st.session_state.current_streak >= 3 else f"**Streak:** {st.session_state.current_streak}")
            st.markdown(f"**Problems Solved:** {st.session_state.total_problems_solved}")
            st.markdown(f"**Badges:** {len(st.session_state.badges)} / 19")

            st.divider()
            st.caption("Math Fundamentals for 5th Grade")


# ---------------------------------------------------------------------------
# Badge notification
# ---------------------------------------------------------------------------

def show_badge_notification(badge_ids: list):
    """Show celebratory notification for newly earned badges."""
    for bid in badge_ids:
        badge = next((b for b in st.session_state.badges if b["id"] == bid), None)
        if badge:
            st.balloons()
            st.success(f"🏆 New Badge Earned: {badge['icon']} **{badge['name']}** - {badge['description']}")


# ---------------------------------------------------------------------------
# Difficulty display
# ---------------------------------------------------------------------------

def show_difficulty_indicator(topic: str):
    """Show current difficulty level with a visual bar."""
    diff = st.session_state.topic_stats[topic]["difficulty"]
    pct = int((diff / 5) * 100)
    labels = {1: "Easy", 2: "Medium", 3: "Hard", 4: "Expert", 5: "Master"}
    st.markdown(f"**Difficulty:** {labels[diff]} (Level {diff}/5)")
    st.markdown(f"""
    <div class="difficulty-bar">
        <div class="difficulty-fill" style="width: {pct}%"></div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("")
