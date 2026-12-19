import streamlit as st
import groq as Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("Ai Interview Assistant")
st.caption("Lanuched by Ruman .k ")
st.caption("This application Will give you question and answer")

role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
role = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])
model = st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-20b","openai/gpt-oss-120b"])
key = st.secrets['GROQ_API_KEY']
