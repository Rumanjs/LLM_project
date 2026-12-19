import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm", layout="centered")

# Sidebar Navigation
st.sidebar.title("Navigation")

menu = st.sidebar.radio("Select Section", ["Page Info", "Profile"])

# Page Information
if menu == "Page Info":

    st.sidebar.header("📚 Page Information")

    st.sidebar.write("**Application:** AI Interview Assistant")

    st.sidebar.write(
        "This application generates frequently asked interview "
        "questions and answers using Artificial Intelligence."
    )

    st.sidebar.subheader("Features")
    st.sidebar.write("- Multiple job roles")
    st.sidebar.write("- Custom difficulty levels")
    st.sidebar.write("- Multiple AI models")
    st.sidebar.write("- Custom number of questions")
    st.sidebar.write("- AI-generated interview answers")

    st.sidebar.subheader("Technologies Used")
    st.sidebar.write("- Python")
    st.sidebar.write("- Streamlit")
    st.sidebar.write("- Groq API")
    st.sidebar.write("- Large Language Models")
    st.sidebar.write("- GitHub")

# Developer Profile
elif menu == "Profile":

    st.sidebar.header("👨‍💻 Developer Profile")

    st.sidebar.subheader("Ruman K")
    st.sidebar.caption("Aspiring AI Engineer | Applied AI Researcher")

    st.sidebar.divider()

    st.sidebar.subheader("📖 About Me")

    st.sidebar.write(
        "I am an Artificial Intelligence and Machine Learning "
        "engineering student passionate about AI research, "
        "intelligent systems, cybersecurity, and developing "
        "innovative solutions to real-world problems."
    )

    st.sidebar.divider()

    st.sidebar.subheader("🎓 Academic Information")

    st.sidebar.write("**Name:** Ruman K")
    st.sidebar.write("**USN:** 1SV24AI035")
    st.sidebar.write("**CGPA:** 7.8")
    st.sidebar.write("**College:** Sridevi Institute of Engineering and Technology")
    st.sidebar.write("**University:** Visvesvaraya Technological University")
    st.sidebar.write("**Degree:** Bachelor of Engineering")
    st.sidebar.write("**Branch:** Artificial Intelligence and Machine Learning")
    st.sidebar.write("**Year:** 3rd Year")
    st.sidebar.write("**Graduation:** 2028")
    st.sidebar.write("**Location:** Karnataka, India")

    st.sidebar.divider()

    st.sidebar.subheader("💻 Technical Skills")

    with st.sidebar.expander("Programming Languages"):
        st.write("- Python")
        st.write("- C")
        st.write("- C++")
        st.write("- SQL")
        st.write("- JavaScript")
        st.write("- HTML and CSS")

    with st.sidebar.expander("Artificial Intelligence"):
        st.write("- Machine Learning")
        st.write("- Deep Learning")
        st.write("- Generative AI")
        st.write("- Agentic AI")
        st.write("- Large Language Models")
        st.write("- Natural Language Processing")
        st.write("- Computer Vision")
        st.write("- Explainable AI")
        st.write("- AI Security")

    with st.sidebar.expander("Tools and Technologies"):
        st.write("- PyTorch")
        st.write("- Scikit-learn")
        st.write("- NumPy and Pandas")
        st.write("- MONAI")
        st.write("- FastAPI")
        st.write("- Flask")
        st.write("- Streamlit")
        st.write("- MongoDB")
        st.write("- MySQL")
        st.write("- Docker")
        st.write("- Git and GitHub")
        st.write("- Linux and WSL")
        st.write("- Power BI")
        st.write("- VS Code")

    st.sidebar.divider()

    st.sidebar.subheader("🚀 Major Projects")

    with st.sidebar.expander("PulmoXAI"):
        st.write(
            "Explainable and uncertainty-aware AI framework "
            "for pulmonary nodule analysis using CT scans."
        )

    with st.sidebar.expander("GPUCommAI"):
        st.write(
            "AI-based GPU communication bottleneck prediction "
            "system for data center optimization."
        )

    with st.sidebar.expander("RYNEX AI"):
        st.write(
            "AI-powered development platform integrating "
            "intelligent coding agents and cybersecurity."
        )

    with st.sidebar.expander("AI Guardian"):
        st.write(
            "AI security framework for prompt injection "
            "detection and secure agent operations."
        )

    with st.sidebar.expander("TraceMind"):
        st.write("Artificial Intelligence research project initiative.")

    with st.sidebar.expander("RESQ-MAP"):
        st.write("Intelligent emergency response and management platform.")

    with st.sidebar.expander("She-Guardian 360"):
        st.write("AI-powered women's safety and emergency assistance platform.")

    with st.sidebar.expander("SecureDeploy AI"):
        st.write("AI-driven secure software deployment platform.")

    st.sidebar.divider()

    st.sidebar.subheader("🔬 Research Interests")

    st.sidebar.write("- Applied Artificial Intelligence")
    st.sidebar.write("- AI in Healthcare")
    st.sidebar.write("- Medical Image Analysis")
    st.sidebar.write("- Explainable AI")
    st.sidebar.write("- Autonomous AI Agents")
    st.sidebar.write("- AI and Cybersecurity")
    st.sidebar.write("- GPU Performance Optimization")
    st.sidebar.write("- Quantum Computing")

    st.sidebar.divider()

    st.sidebar.subheader("🏆 Activities and Achievements")

    st.sidebar.write("- Smart India Hackathon 2026 Shortlisted")
    st.sidebar.write("- IEEE Coding Competition Participation")
    st.sidebar.write("- Bangalore Tech Summit 2026")
    st.sidebar.write("- Technical Hackathons and Ideathons")
    st.sidebar.write("- Python Technical Training")
    st.sidebar.write("- AI Research and Development")

    st.sidebar.divider()

    st.sidebar.subheader("🌟 Personal Strengths")

    st.sidebar.write("- Problem-solving")
    st.sidebar.write("- Research-oriented mindset")
    st.sidebar.write("- Innovation and creativity")
    st.sidebar.write("- Continuous learning")
    st.sidebar.write("- Team collaboration")
    st.sidebar.write("- Entrepreneurial mindset")

    st.sidebar.divider()

    st.sidebar.subheader("🎯 Career Objectives")

    st.sidebar.write(
        "To become an AI Engineer and Applied AI Researcher "
        "specializing in Generative AI, Agentic AI and AI Security."
    )

    st.sidebar.write(
        "To pursue higher education in Artificial Intelligence "
        "and Machine Learning and contribute to international "
        "research publications and innovative AI solutions."
    )

    st.sidebar.info(
        "My Vision: To build intelligent, secure, scalable "
        "and impactful technologies for the future."
    )

    st.sidebar.caption("Ruman K © 2026")


# Main Application
st.title("AI Interview Assistant")
st.caption("Launched by Fiza")
st.caption("This application generates Questions and Answers for Interviews")

role = st.selectbox(
    "Job role",
    [
        "Python Developer",
        "ML Developer",
        "Data Analyst",
        "Software Engineer",
        "Network Engineer"
    ]
)

difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

mymodel = st.selectbox(
    "Model",
    [
        "openai/gpt-oss-120b",
        "openai/gpt-oss-20b",
        "qwen/qwen3.8-27b"
    ]
)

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
