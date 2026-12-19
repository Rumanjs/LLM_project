import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm", layout="centered")

# Sidebar
st.sidebar.title("Navigation")

menu = st.sidebar.radio("Select Section", ["Page Info", "Profile"])

if menu == "Page Info":
    st.sidebar.header("📚 Page Information")
    st.sidebar.write("**Application:** AI Interview Assistant")
    st.sidebar.write("**Description:** This application generates frequently asked interview questions and answers using AI.")

    st.sidebar.subheader("Features")
    st.sidebar.write("- Multiple job roles")
    st.sidebar.write("- Custom difficulty levels")
    st.sidebar.write("- Multiple AI models")
    st.sidebar.write("- Custom number of questions")
    st.sidebar.write("- AI-generated answers")

    st.sidebar.subheader("Technologies Used")
    st.sidebar.write("- Python")
    st.sidebar.write("- Streamlit")
    st.sidebar.write("- Groq API")
    st.sidebar.write("- Large Language Models")
    st.sidebar.write("- GitHub")

elif menu == "Profile":
    st.sidebar.header("👨‍💻 My Profile")
    st.sidebar.write("**Name:** Ruman K")
    st.sidebar.write("**USN:** 1SV24AI035")
    st.sidebar.write("**CGPA:** 7.8")
    st.sidebar.write("**College:** Sridevi Institute of Engineering and Technology")
    st.sidebar.write("**Degree:** Bachelor of Engineering")
    st.sidebar.write("**Branch:** Artificial Intelligence and Machine Learning")
    st.sidebar.write("**Year:** 3rd Year")
    st.sidebar.write("**Graduation:** 2028")

    st.sidebar.subheader("Technical Interests")
    st.sidebar.write("- Artificial Intelligence")
    st.sidebar.write("- Machine Learning")
    st.sidebar.write("- Deep Learning")
    st.sidebar.write("- Generative AI")
    st.sidebar.write("- Agentic AI")
    st.sidebar.write("- AI Security")

    st.sidebar.subheader("Career Objective")
    st.sidebar.write("To become an AI Engineer and Applied AI Researcher, developing innovative and intelligent solutions.")

# Main Application
st.title("AI Interview Assistant")
st.caption("Launched by Fiza")
st.caption("This application generates Questions and Answers for Interviews")

role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])

difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])

mymodel = st.selectbox("Model", ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"])

num_questions = st.slider("Number of Questions", 1, 10, 5)

key = st.secrets["GROQ_API_KEY"]

prompt = f"Give {num_questions} frequently asked interview questions with answers for the job role {role} with {difficulty} difficulty level."

client = Groq(api_key=key)

if st.button("Generate"):
    response = client.chat.completions.create(
        model=mymodel,
        messages=[
            {
                "role": "system",
                "content": "You are an expert and experienced Technical Interviewer"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    st.write(response.choices[0].message.content)

st.caption("Powered by GitHub and Streamlit")
