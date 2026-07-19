import streamlit as st
import utils

st.set_page_config(page_title="Topic Trainer", page_icon="🧠", layout="wide")
utils.load_css("style.css")
utils.show_header(title="Topic Trainer", subtitle="Generate and practice topic-specific questions")

_, qg_model = utils.load_models()

st.markdown('<div class="c-card"><div class="title">🧠 Topic Trainer</div><div class="muted">Generate interview-style Q&A for any topic.</div></div>', unsafe_allow_html=True)

topic_text = st.text_area("Enter your topic or concept:", height=200)
if st.button("Generate Questions"):
    with st.spinner("Generating..."):
        prompt = f"Generate 5 interview questions with brief answers about {topic_text}."
        res = qg_model(prompt, max_length=256)
        st.success(res[0]['generated_text'])
