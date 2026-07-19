import streamlit as st
import utils
import pandas as pd

st.set_page_config(page_title="Question Bank", page_icon="📝", layout="wide")
utils.load_css("style.css")
utils.show_header(title="Question Bank", subtitle="Save and manage your questions")

if "qbank" not in st.session_state:
    st.session_state.qbank = []

q = st.text_input("Enter Question:")
a = st.text_area("Answer:")

if st.button("Add to Bank"):
    if q and a:
        st.session_state.qbank.append({"Question": q, "Answer": a})
        st.success("Added!")
    else:
        st.warning("Enter both question and answer.")

if st.session_state.qbank:
    df = pd.DataFrame(st.session_state.qbank)
    st.dataframe(df)
    st.download_button("Download CSV", df.to_csv(index=False), file_name="question_bank.csv")
