"""Centralized session state initialization."""
import streamlit as st
from datetime import datetime


def init_state():
    """Initialize all session state variables if not already set."""
    defaults = {
        # Player profile
        "player_name": "",
        "name_set": False,

        # Points and leveling
        "total_points": 0,
        "current_level": 1,

        # Global stats
        "total_problems_solved": 0,
        "total_problems_attempted": 0,
        "current_streak": 0,
        "best_streak": 0,

        # Per-topic stats: {topic: {attempted, correct, difficulty, history[]}}
        "topic_stats": {
            "fractions": {"attempted": 0, "correct": 0, "difficulty": 1, "history": []},
            "lcm": {"attempted": 0, "correct": 0, "difficulty": 1, "history": []},
            "gcf": {"attempted": 0, "correct": 0, "difficulty": 1, "history": []},
            "division": {"attempted": 0, "correct": 0, "difficulty": 1, "history": []},
        },

        # Badges earned: list of badge dicts {id, name, icon, description, earned_at}
        "badges": [],

        # Quiz history: list of {date, topics, score, total, details[]}
        "quiz_history": [],

        # Challenge history per topic
        "challenge_history": {
            "fractions": [],
            "lcm": [],
            "gcf": [],
            "division": [],
        },

        # Current practice problem (per topic)
        "current_problem": None,
        "show_hint": False,
        "show_steps": False,
        "answered_current": False,
        "last_answer_correct": None,

        # Current challenge state
        "challenge_active": False,
        "challenge_problems": [],
        "challenge_answers": [],
        "challenge_index": 0,
        "challenge_submitted": False,

        # Quiz state
        "quiz_active": False,
        "quiz_problems": [],
        "quiz_answers": [],
        "quiz_index": 0,
        "quiz_submitted": False,
        "quiz_topics": [],

        # Topics explored (for badge tracking)
        "topics_explored": set(),

        # Session start time
        "session_start": datetime.now().isoformat(),
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
