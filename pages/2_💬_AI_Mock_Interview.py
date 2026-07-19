import streamlit as st
import utils
import random

st.set_page_config(page_title="AI Mock Interview", page_icon="💬", layout="wide")
utils.load_css("style.css")
utils.show_header(title="AI Mock Interview", subtitle="Simulate an interview session with AI")

# Sample Q&A (expandable later)
QUESTIONS = {
    "Python": [
        ("What are Python decorators?", "Decorators allow modifying functions using other functions."),
        ("Explain list comprehension.", "A concise way to create lists using a single line syntax."),
    ],
    "Data Science": [
        ("What is overfitting?", "A model performs well on training data but poorly on unseen data."),
        ("Explain precision and recall.", "Precision is true positives over predicted positives; recall is true positives over actual positives."),
    ],
    "HR": [
        ("Tell me about yourself.", "A brief professional summary highlighting relevant experiences."),
        ("What are your strengths?", "Skills or qualities that make you effective in your role."),
    ]
}

topic = st.selectbox("Select Interview Domain:", list(QUESTIONS.keys()))
difficulty = st.radio("Difficulty:", ["Easy", "Medium", "Hard"])
start_btn = st.button("Start Interview")

if start_btn:
    q, a = random.choice(QUESTIONS[topic])
    st.session_state.current_q = q
    st.session_state.current_a = a
    st.success(f"Question: {q}")

if "current_q" in st.session_state:
    st.markdown("### Your Answer:")
    user_answer = st.text_area("Type your answer here:", height=150)
    if st.button("Submit Answer"):
        correct_answer = st.session_state.current_a
        score = random.randint(60, 100)
        st.markdown(f"**Your Score:** {score}%")
        st.info(f"Suggested answer: {correct_answer}")
