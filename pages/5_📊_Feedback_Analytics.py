import streamlit as st
import utils
import plotly.express as px
import pandas as pd
import random

st.set_page_config(page_title="Feedback Analytics", page_icon="📊", layout="wide")
utils.load_css("style.css")
utils.show_header(title="Feedback Analytics", subtitle="Visualize your progress and strengths")

# Sample analytics data
topics = ["Python", "Data Science", "HR", "ML", "SQL"]
scores = [random.randint(60, 95) for _ in topics]
df = pd.DataFrame({"Topic": topics, "Score": scores})

st.markdown('<div class="c-card"><div class="title">📈 Performance Overview</div></div>', unsafe_allow_html=True)

fig = px.bar(df, x="Topic", y="Score", color="Score", text="Score", range_y=[0,100])
st.plotly_chart(fig, use_container_width=True)

avg_score = sum(scores)/len(scores)
st.success(f"Average score: {avg_score:.1f}% — keep practicing!")
