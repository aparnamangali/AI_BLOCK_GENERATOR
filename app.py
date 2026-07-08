import streamlit as st
from utils import page_header
from blog_generator import generate_blog

st.set_page_config(page_title="AI Blog Generator", layout="wide")

page_header()

topic = st.text_input("Enter Blog Topic")
tone = st.selectbox("Tone", ["Professional", "Friendly", "Technical", "Funny"])
length = st.selectbox("Length", ["Short", "Medium", "Long"])

if st.button("Generate Blog"):
    if topic:
        blog = generate_blog(topic, tone, length)
        st.write(blog)
    else:
        st.warning("Please enter a topic")