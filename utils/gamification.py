"""Points, levels, and badges system."""
import streamlit as st
from datetime import datetime

# ---------------------------------------------------------------------------
# Level definitions (1-20)
# ---------------------------------------------------------------------------

LEVEL_TITLES = {
    1: "Math Beginner",
    2: "Number Explorer",
    3: "Problem Solver",
    4: "Calculation Cadet",
    5: "Math Apprentice",
    6: "Digit Detective",
    7: "Number Cruncher",
    8: "Math Adventurer",
    9: "Equation Expert",
    10: "Number Ninja",
    11: "Math Warrior",
    12: "Fraction Fighter",
    13: "Division Dragon",
    14: "Math Magician",
    15: "Number Wizard",
    16: "Math Master",
    17: "Calculation Champion",
    18: "Math Genius",
    19: "Number Hero",
    20: "Math Legend",
}

def xp_for_level(level: int) -> int:
    """XP required to reach a given level (quadratic curve)."""
    if level <= 1:
        return 0
    # Level 2: 50, Level 20: ~9500
    return int(50 * (level - 1) + 25 * (level - 1) ** 2)


def get_level_info() -> dict:
    """Get current level, title, XP progress."""
    total = st.session_state.total_points
    current_level = 1
    for lv in range(2, 21):
        if total >= xp_for_level(lv):
            current_level = lv
        else:
            break

    st.session_state.current_level = current_level
    xp_current_level = xp_for_level(current_level)
    xp_next_level = xp_for_level(min(current_level + 1, 20))
    progress = total - xp_current_level
    needed = max(xp_next_level - xp_current_level, 1)

    return {
        "level": current_level,
        "title": LEVEL_TITLES[current_level],
        "total_xp": total,
        "xp_into_level": progress,
        "xp_needed": needed,
        "progress_pct": min(progress / needed, 1.0),
        "is_max": current_level >= 20,
    }


# ---------------------------------------------------------------------------
# Points
# ---------------------------------------------------------------------------

BASE_POINTS = {1: 5, 2: 10, 3: 15, 4: 25, 5: 40}

def award_points(difficulty: int) -> int:
    """Award points for a correct answer, applying streak multiplier. Returns points awarded."""
    base = BASE_POINTS.get(difficulty, 10)
    streak = st.session_state.current_streak

    if streak >= 10:
        multiplier = 3.0
    elif streak >= 5:
        multiplier = 2.0
    elif streak >= 3:
        multiplier = 1.5
    else:
        multiplier = 1.0

    points = int(base * multiplier)
    old_level = st.session_state.current_level
    st.session_state.total_points += points

    # Check for level up
    new_info = get_level_info()
    if new_info["level"] > old_level:
        check_badges()  # Level badges

    return points


# ---------------------------------------------------------------------------
# Badge definitions
# ---------------------------------------------------------------------------

BADGE_DEFS = [
    # Milestone badges
    {"id": "first_problem", "name": "First Steps", "icon": "🌟",
     "description": "Solve your very first problem!"},
    {"id": "ten_problems", "name": "Getting Started", "icon": "📝",
     "description": "Solve 10 problems."},
    {"id": "fifty_problems", "name": "Halfway Hero", "icon": "🏅",
     "description": "Solve 50 problems."},
    {"id": "hundred_problems", "name": "Century Club", "icon": "💯",
     "description": "Solve 100 problems!"},

    # Streak badges
    {"id": "streak_5", "name": "On Fire!", "icon": "🔥",
     "description": "Get 5 correct answers in a row."},
    {"id": "streak_10", "name": "Unstoppable", "icon": "⚡",
     "description": "Get 10 correct answers in a row."},
    {"id": "streak_20", "name": "Legendary Streak", "icon": "🌈",
     "description": "Get 20 correct answers in a row!"},

    # Mastery badges (reach tier 5)
    {"id": "master_fractions", "name": "Fraction Master", "icon": "🍕",
     "description": "Reach difficulty level 5 in Improper Fractions."},
    {"id": "master_lcm", "name": "LCM Master", "icon": "🔢",
     "description": "Reach difficulty level 5 in LCM."},
    {"id": "master_gcf", "name": "GCF Master", "icon": "🎯",
     "description": "Reach difficulty level 5 in GCF."},
    {"id": "master_division", "name": "Division Master", "icon": "✂️",
     "description": "Reach difficulty level 5 in Long Division."},

    # Quiz badges
    {"id": "first_quiz", "name": "Quiz Taker", "icon": "📋",
     "description": "Complete your first quiz."},
    {"id": "perfect_quiz", "name": "Perfect Score!", "icon": "🏆",
     "description": "Get 100% on a quiz."},

    # Level badges
    {"id": "level_5", "name": "Rising Star", "icon": "⭐",
     "description": "Reach Level 5."},
    {"id": "level_10", "name": "Number Ninja", "icon": "🥷",
     "description": "Reach Level 10!"},
    {"id": "level_20", "name": "Math Legend", "icon": "👑",
     "description": "Reach the maximum Level 20!"},

    # Explorer badges
    {"id": "explorer", "name": "Explorer", "icon": "🧭",
     "description": "Try all 4 math topics."},

    # Challenge badges
    {"id": "challenge_perfect", "name": "Challenge Ace", "icon": "💎",
     "description": "Get a perfect score on a Challenge set."},
    {"id": "five_challenges", "name": "Challenge Veteran", "icon": "🎖️",
     "description": "Complete 5 Challenge sets."},
]


def _has_badge(badge_id: str) -> bool:
    return any(b["id"] == badge_id for b in st.session_state.badges)


def _award_badge(badge_id: str) -> bool:
    """Award a badge if not already earned. Returns True if newly awarded."""
    if _has_badge(badge_id):
        return False
    badge_def = next(b for b in BADGE_DEFS if b["id"] == badge_id)
    st.session_state.badges.append({
        **badge_def,
        "earned_at": datetime.now().isoformat(),
    })
    return True


def check_badges() -> list:
    """Check all badge conditions and award any newly earned. Returns list of newly earned badges."""
    newly_earned = []
    solved = st.session_state.total_problems_solved
    streak = st.session_state.best_streak
    level = st.session_state.current_level

    # Milestone badges
    if solved >= 1 and _award_badge("first_problem"):
        newly_earned.append("first_problem")
    if solved >= 10 and _award_badge("ten_problems"):
        newly_earned.append("ten_problems")
    if solved >= 50 and _award_badge("fifty_problems"):
        newly_earned.append("fifty_problems")
    if solved >= 100 and _award_badge("hundred_problems"):
        newly_earned.append("hundred_problems")

    # Streak badges
    if streak >= 5 and _award_badge("streak_5"):
        newly_earned.append("streak_5")
    if streak >= 10 and _award_badge("streak_10"):
        newly_earned.append("streak_10")
    if streak >= 20 and _award_badge("streak_20"):
        newly_earned.append("streak_20")

    # Mastery badges
    topics_mastery = {
        "fractions": "master_fractions",
        "lcm": "master_lcm",
        "gcf": "master_gcf",
        "division": "master_division",
    }
    for topic, badge_id in topics_mastery.items():
        if st.session_state.topic_stats[topic]["difficulty"] >= 5:
            if _award_badge(badge_id):
                newly_earned.append(badge_id)

    # Level badges
    if level >= 5 and _award_badge("level_5"):
        newly_earned.append("level_5")
    if level >= 10 and _award_badge("level_10"):
        newly_earned.append("level_10")
    if level >= 20 and _award_badge("level_20"):
        newly_earned.append("level_20")

    # Explorer badge
    if len(st.session_state.topics_explored) >= 4 and _award_badge("explorer"):
        newly_earned.append("explorer")

    # Quiz badges
    if len(st.session_state.quiz_history) >= 1 and _award_badge("first_quiz"):
        newly_earned.append("first_quiz")
    for quiz in st.session_state.quiz_history:
        if quiz["score"] == quiz["total"]:
            if _award_badge("perfect_quiz"):
                newly_earned.append("perfect_quiz")
            break

    # Challenge badges
    total_challenges = sum(len(v) for v in st.session_state.challenge_history.values())
    if total_challenges >= 5 and _award_badge("five_challenges"):
        newly_earned.append("five_challenges")
    for topic_challenges in st.session_state.challenge_history.values():
        for ch in topic_challenges:
            if ch.get("score") == ch.get("total"):
                if _award_badge("challenge_perfect"):
                    newly_earned.append("challenge_perfect")
                break

    return newly_earned


def get_badge_defs():
    """Return all badge definitions."""
    return BADGE_DEFS
