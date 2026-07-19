# pages/1_🏠_Dashboard.py — InterPrep AI Dashboard
import streamlit as st
import utils
import random
from datetime import datetime

# --- PAGE CONFIG ---
st.set_page_config(page_title="Dashboard - InterPrep AI", page_icon="🏠", layout="wide")

# --- LOAD STYLES & HEADER ---
utils.load_css("style.css")
utils.show_navigation()
utils.show_header(title="Dashboard", subtitle="Your central hub for interview preparation insights")

# --- WELCOME CARD ---
st.markdown(f"""
<div class="c-card">
  <div class="title">🏠 Welcome back!</div>
  <div class="muted">
    {datetime.now().strftime('%A, %B %d, %Y')}<br>
    Track your progress, review past sessions, and continue mastering your interview skills.
  </div>
</div>
""", unsafe_allow_html=True)

# --- MOCK STATS / PLACEHOLDERS ---
st.header("Your Interview Prep Summary")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown('<div class="c-metric"><h3>💬 Mock Interviews</h3><div class="helper">5 Sessions</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="c-metric"><h3>🧠 Topics Practiced</h3><div class="helper">12 Topics</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="c-metric"><h3>⭐ Avg. Feedback</h3><div class="helper">84%</div></div>', unsafe_allow_html=True)
with col4:
    streak = random.randint(1, 14)
    st.markdown(f'<div class="c-metric"><h3>🔥 Streak</h3><div class="helper">{streak} Days</div></div>', unsafe_allow_html=True)

st.markdown("---")

# --- RECENT ACTIVITY TABLE (STATIC MOCKUP) ---
st.subheader("📅 Recent Interview Sessions")

st.table([
    {"Date": "Nov 5, 2025", "Topic": "Python Basics", "Score": "82%", "Type": "Technical"},
    {"Date": "Nov 4, 2025", "Topic": "HR Round", "Score": "76%", "Type": "Behavioral"},
    {"Date": "Nov 3, 2025", "Topic": "Data Structures", "Score": "89%", "Type": "Technical"},
])

st.markdown("---")

# --- ACTIONS / SHORTCUTS ---
st.subheader("🚀 Quick Actions")
colA, colB, colC = st.columns(3)

with colA:
    st.markdown("""
    <div class="c-card">
      <div class="title">💬 Start a Mock Interview</div>
      <div class="muted">Simulate a real interview experience for your chosen role.</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Go to Mock Interview"):
        st.switch_page("pages/2_💬_AI_Mock_Interview.py")

with colB:
    st.markdown("""
    <div class="c-card">
      <div class="title">🧠 Practice a Topic</div>
      <div class="muted">Generate fresh questions on any topic you’re learning.</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Open Topic Trainer"):
        st.switch_page("pages/3_🧠_Topic_Trainer.py")

with colC:
    st.markdown("""
    <div class="c-card">
      <div class="title">📊 View Analytics</div>
      <div class="muted">See your improvement trends and identify weak areas.</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("View Analytics"):
        st.switch_page("pages/5_📊_Feedback_Analytics.py")

st.markdown("---")

# --- MOTIVATION FOOTER ---
quotes = [
    "Success is where preparation and opportunity meet.",
    "Practice like you've never won, perform like you've never lost.",
    "Interviews test not just knowledge but composure.",
    "Every question you answer builds confidence for the next."
]
st.info(f"💡 *{random.choice(quotes)}*")

st.markdown(
    "<p style='text-align:center; color:#777; margin-top:25px;'>InterPrep AI © 2025 — Built with ❤️ using Streamlit & Transformers</p>",
    unsafe_allow_html=True
)
