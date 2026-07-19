import streamlit as st
import requests
from typing import Optional
from transformers import pipeline

# ============ CSS LOADER ============
def load_css(file_name: str = "style.css"):
    with open(file_name, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# ============ ANIMATED HEADER ============
@st.cache_resource(show_spinner=False)
def _load_lottie(url: str, timeout: int = 6) -> Optional[dict]:
    try:
        r = requests.get(url, timeout=timeout)
        if r.status_code == 200:
            return r.json()
    except Exception:
        return None
    return None


def _render_lottie_safe(lottie_json: dict, height: int = 52, key: str = "header_anim"):
    try:
        from streamlit_lottie import st_lottie
        st_lottie(lottie_json, height=height, key=key)
        return True
    except Exception:
        return False


def show_header(
    title: str = "InterPrep AI",
    subtitle: str = "Your AI-Powered Interview Coach",
    lottie_url: str = "https://assets2.lottiefiles.com/packages/lf20_w51pcehl.json",
    height: int = 52
):
    lottie_json = _load_lottie(lottie_url)
    st.markdown(f"""
    <div style='display:flex;align-items:center;gap:14px;margin-bottom:18px;'>
        <div style='width:60px;height:60px;background:rgba(255,255,255,0.03);border-radius:14px;display:flex;align-items:center;justify-content:center;'>
            <!-- Lottie here -->
        </div>
        <div>
            <div style='font-size:26px;font-weight:700;color:#fff;margin-bottom:2px;'>{title}</div>
            <div style='color:#9aa0a6;font-size:14px;'>{subtitle}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if lottie_json:
        _render_lottie_safe(lottie_json, height=height)


# ============ MODEL LOADER ============
@st.cache_resource(show_spinner=False)
def load_models():
    """Load Hugging Face pipelines for Q&A and summarization"""
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    qg_model = pipeline("text2text-generation", model="google/flan-t5-base")
    return summarizer, qg_model


def show_navigation():
    """
    Renders a top navigation bar using st.page_link for smooth transitions.
    """
    st.error("Debug: Navigation Loaded")
    st.markdown("""
    <style>
    div[data-testid="stPageLink-NavLink"] {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        padding: 0.5rem 1rem;
        transition: all 0.3s ease;
    }
    div[data-testid="stPageLink-NavLink"]:hover {
        background-color: rgba(255, 255, 255, 0.1);
        border-color: rgba(255, 255, 255, 0.2);
        transform: translateY(-2px);
    }
    </style>
    """, unsafe_allow_html=True)

    cols = st.columns(5)
    
    with cols[0]:
        st.page_link("pages/1_🏠_Dashboard.py", label="Dashboard", icon="🏠")
    with cols[1]:
        st.page_link("pages/2_💬_AI_Mock_Interview.py", label="Mock Interview", icon="💬")
    with cols[2]:
        st.page_link("pages/3_🧠_Topic_Trainer.py", label="Topic Trainer", icon="🧠")
    with cols[3]:
        st.page_link("pages/4_📝_Question_Bank.py", label="Question Bank", icon="📝")
    with cols[4]:
        st.page_link("pages/5_📊_Feedback_Analytics.py", label="Analytics", icon="📊")
    
    st.markdown("---")
