# app.py — InterPrep AI Main Dashboard
import streamlit as st
import utils

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="InterPrep AI - Interview Preparation Platform",
    page_icon="🎯",
    layout="wide"
)

# --- LOAD STYLES & HEADER ---
utils.load_css("style.css")
utils.show_header(
    title="InterPrep AI",
    subtitle="Your AI-powered interview preparation coach"
)

# --- HERO CARD ---
st.markdown("""
<div class="c-card">
  <div class="title">🎯 InterPrep AI</div>
  <div class="muted">
    Master interviews through interactive mock sessions, topic trainers, and intelligent feedback — all powered by AI.
  </div>
</div>
""", unsafe_allow_html=True)

# --- DASHBOARD METRICS ---
st.header("Dashboard Overview")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(
        '<div class="c-metric"><h3>🧠 Topics Mastered</h3><div class="helper">5</div></div>',
        unsafe_allow_html=True
    )
with col2:
    st.markdown(
        '<div class="c-metric"><h3>💬 Mock Interviews</h3><div class="helper">3 Completed</div></div>',
        unsafe_allow_html=True
    )
with col3:
    st.markdown(
        '<div class="c-metric"><h3>📊 Avg. Feedback Score</h3><div class="helper">87%</div></div>',
        unsafe_allow_html=True
    )

st.markdown("---")

# --- INTRO / NAVIGATION GUIDE ---
st.subheader("Get Started")
st.write("""
Welcome to **InterPrep AI**, your intelligent interview companion.  
Use the sidebar to explore various tools for mastering your interview preparation.

### 🔹 Main Modules:
- 💬 **AI Mock Interview** — Simulate a real interview with AI in various domains (Python, Data Science, HR, etc.).
- 🧠 **Topic Trainer** — Generate curated Q&A sets for any topic or concept you want to master.
- 📝 **Question Bank** — Store and manage your favorite interview questions.
- 📊 **Feedback Analytics** — Visualize your performance over time and track improvement.

### 💡 Tip:
Start with **AI Mock Interview** to experience a live, adaptive Q&A session.
""")

# --- FOOTER CARD ---
st.markdown("""
<div class="c-card" style="margin-top: 25px;">
  <div class="title">🚀 Pro Tip</div>
  <div class="muted">
    Each session adapts to your answers — the better you perform, the more challenging questions you'll face. 
    Stay consistent and review your analytics for steady improvement!
  </div>
</div>
""", unsafe_allow_html=True)

# --- OPTIONAL FOOTER ---
st.markdown(
    "<p style='text-align:center; color:#666; margin-top:40px;'>Built with ❤️ using Streamlit & Hugging Face Transformers</p>",
    unsafe_allow_html=True
)
