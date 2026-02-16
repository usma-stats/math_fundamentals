"""Adaptive difficulty engine using rolling window + streak shortcuts."""
import streamlit as st

WINDOW_SIZE = 10
PROMOTE_THRESHOLD = 0.80  # >= 80% in window -> go up
DEMOTE_THRESHOLD = 0.40   # <= 40% in window -> go down
STREAK_PROMOTE = 5         # 5 correct in a row -> immediate promote
STREAK_DEMOTE = 3          # 3 wrong in a row -> immediate demote
MIN_DIFFICULTY = 1
MAX_DIFFICULTY = 5


def record_attempt(topic: str, correct: bool):
    """Record an attempt and adjust difficulty if needed."""
    stats = st.session_state.topic_stats[topic]
    stats["attempted"] += 1
    if correct:
        stats["correct"] += 1

    # Append to history (True/False)
    stats["history"].append(correct)

    # Update global stats
    st.session_state.total_problems_attempted += 1
    if correct:
        st.session_state.total_problems_solved += 1
        st.session_state.current_streak += 1
        if st.session_state.current_streak > st.session_state.best_streak:
            st.session_state.best_streak = st.session_state.current_streak
    else:
        st.session_state.current_streak = 0

    # Adjust difficulty
    _adjust_difficulty(topic)


def _adjust_difficulty(topic: str):
    """Check rolling window and streaks to adjust difficulty."""
    stats = st.session_state.topic_stats[topic]
    history = stats["history"]
    current = stats["difficulty"]

    # Streak shortcuts (check recent history for this topic)
    if len(history) >= STREAK_PROMOTE:
        if all(history[-STREAK_PROMOTE:]):
            stats["difficulty"] = min(MAX_DIFFICULTY, current + 1)
            return

    if len(history) >= STREAK_DEMOTE:
        if not any(history[-STREAK_DEMOTE:]):
            stats["difficulty"] = max(MIN_DIFFICULTY, current - 1)
            return

    # Rolling window
    window = history[-WINDOW_SIZE:]
    if len(window) >= 5:  # Need at least 5 to evaluate
        accuracy = sum(window) / len(window)
        if accuracy >= PROMOTE_THRESHOLD:
            stats["difficulty"] = min(MAX_DIFFICULTY, current + 1)
        elif accuracy <= DEMOTE_THRESHOLD:
            stats["difficulty"] = max(MIN_DIFFICULTY, current - 1)


def get_difficulty(topic: str) -> int:
    """Get current difficulty for a topic."""
    return st.session_state.topic_stats[topic]["difficulty"]
