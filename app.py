

import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv

from interview_engine import (
    get_questions,
    evaluate_answer,
    get_ai_feedback
)

from speech_utils import (
    speech_to_text,
    text_to_speech
)

load_dotenv()

st.set_page_config(
    page_title="CareerCoach AI",
    page_icon="🎯",
    layout="wide"
)


# ================= MODERN UI THEME =================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0b1020;
    --panel: #141b2e;
    --panel-soft: #1a2340;
    --accent: #8b5cf6;
    --accent2: #06b6d4;
    --text: #f3f4f6;
    --muted: #a7b0c5;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 5%, rgba(139, 92, 246, .20), transparent 28%),
        radial-gradient(circle at 90% 15%, rgba(6, 182, 212, .14), transparent 25%),
        linear-gradient(135deg, #0b1020 0%, #10172a 55%, #0b1020 100%);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(0, 0, 0, 0);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #141b2e 0%, #101629 100%);
    border-right: 1px solid rgba(148, 163, 184, .15);
}

[data-testid="stSidebar"] * {
    color: #e5e7eb;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1 {
    font-weight: 800 !important;
    letter-spacing: -1.4px;
    background: linear-gradient(90deg, #ffffff, #c4b5fd, #67e8f9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

h2, h3 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #d7deeb;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(30, 41, 68, .9), rgba(20, 27, 46, .9));
    border: 1px solid rgba(139, 92, 246, .22);
    border-radius: 18px;
    padding: 18px 20px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, .18);
}

div[data-testid="stMetricLabel"] {
    color: #a7b0c5;
}

div[data-testid="stMetricValue"] {
    color: #ffffff;
    font-weight: 800;
}

/* Inputs */
.stTextInput input,
.stTextArea textarea,
[data-testid="stNumberInput"] input {
    background: #121a2d !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #465574 !important;
    border-radius: 12px !important;
    caret-color: #a78bfa !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #9caac4 !important;
    -webkit-text-fill-color: #9caac4 !important;
    opacity: 1 !important;
}

/* SELECTBOX CLOSED STATE: white box, selected value pure black */
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #ffffff !important;
    border: 1px solid #465574 !important;
    border-radius: 12px !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] span,
[data-testid="stSelectbox"] div[data-baseweb="select"] input,
[data-testid="stSelectbox"] div[data-baseweb="select"] div[role="button"] {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

/* Selectbox dropdown menu: white background and pure black option text */
ul[data-baseweb="menu"],
div[role="listbox"] {
    background: #ffffff !important;
    border: 1px solid #d1d5db !important;
}

li[role="option"],
li[role="option"] *,
div[role="option"],
div[role="option"] * {
    background: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

li[role="option"]:hover,
div[role="option"]:hover,
li[role="option"][aria-selected="true"],
div[role="option"][aria-selected="true"] {
    background: #e5e7eb !important;
}

li[role="option"]:hover *,
div[role="option"]:hover *,
li[role="option"][aria-selected="true"] *,
div[role="option"][aria-selected="true"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Focus styles */
.stTextArea textarea:focus,
.stTextInput input:focus,
div[data-baseweb="select"] > div:focus-within {
    border-color: #8b5cf6 !important;
    box-shadow: 0 0 0 2px rgba(139, 92, 246, .22) !important;
}

/* Buttons */
.stButton button, .stDownloadButton button {
    border: 0;
    border-radius: 12px;
    padding: .65rem 1.1rem;
    font-weight: 700;
    color: white;
    background: linear-gradient(90deg, #7c3aed, #4f46e5);
    box-shadow: 0 6px 18px rgba(124, 58, 237, .22);
    transition: transform .15s ease, box-shadow .15s ease;
}

.stButton button:hover, .stDownloadButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(124, 58, 237, .35);
    color: white;
    border: 0;
}

[data-testid="stAlert"] {
    border-radius: 14px;
    border: 1px solid rgba(139, 92, 246, .25);
    background: rgba(30, 41, 68, .65);
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #8b5cf6, #06b6d4);
    border-radius: 20px;
}

[data-testid="stExpander"] {
    background: rgba(20, 27, 46, .72);
    border: 1px solid rgba(148, 163, 184, .16);
    border-radius: 14px;
}

[data-testid="stDataFrame"] {
    border: 1px solid rgba(148, 163, 184, .18);
    border-radius: 14px;
    overflow: hidden;
}

hr {
    border-color: rgba(148, 163, 184, .15);
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem .8rem 2rem .8rem;
    }
    h1 {
        font-size: 2rem !important;
    }
}
</style>
""", unsafe_allow_html=True)

# ================= END MODERN UI THEME =================


# Session state
if "question_index" not in st.session_state:
    st.session_state.question_index = 0

if "history" not in st.session_state:
    st.session_state.history = []

if "questions" not in st.session_state:
    st.session_state.questions = []

st.title("🎯 CareerCoach AI")
st.subheader("Your Personal AI Interview Coach")

st.write(
    "Practice interviews, improve your answers "
    "and build confidence with AI."
)

st.sidebar.title("Interview Settings")

name = st.sidebar.text_input(
    "Enter your name",
    placeholder="Your name"
)

role = st.sidebar.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "AI/ML Engineer",
        "Web Developer",
        "Data Analyst",
        "Software Engineer"
    ]
)

interview_type = st.sidebar.selectbox(
    "Interview Type",
    ["Technical", "HR", "Mixed"]
)

difficulty = st.sidebar.selectbox(
    "Difficulty Level",
    ["Easy", "Medium", "Hard"]
)

num_questions = st.sidebar.slider(
    "Number of Questions",
    3, 10, 5
)

if st.sidebar.button("Start Interview"):
    st.session_state.questions = get_questions(
        role,
        interview_type,
        difficulty,
        num_questions
    )

    st.session_state.question_index = 0
    st.session_state.history = []

    st.rerun()


if st.session_state.questions:

    questions = st.session_state.questions
    index = st.session_state.question_index

    if index < len(questions):

        st.progress(
            (index + 1) / len(questions)
        )

        st.markdown(
            f"### Question {index + 1} of {len(questions)}"
        )

        question = questions[index]

        st.info(question)

        if st.button("🔊 Listen to Question"):
            audio_bytes = text_to_speech(question)

            if audio_bytes:
                st.audio(
                    audio_bytes,
                    format="audio/mp3"
                )

        st.markdown("### Your Answer")

        answer = st.text_area(
            "Type your answer here",
            height=180,
            key=f"answer_{index}"
        )

        st.markdown("Or record your answer")

        audio_file = st.audio_input(
            "Record your answer"
        )

        if st.button("Convert Voice to Text"):
            if audio_file:
                converted = speech_to_text(
                    audio_file.getvalue()
                )

                if converted:
                    st.session_state[
                        f"answer_{index}"
                    ] = converted

                    st.success("Speech converted!")
                    st.write(converted)
                    st.rerun()
            else:
                st.warning("Please record your answer.")

        if st.button("Submit Answer", type="primary"):

            final_answer = st.session_state.get(
                f"answer_{index}", ""
            )

            if final_answer.strip():

                score, details = evaluate_answer(
                    question,
                    final_answer
                )

                feedback = get_ai_feedback(
                    question,
                    final_answer,
                    role
                )

                st.session_state.history.append({
                    "Question": question,
                    "Answer": final_answer,
                    "Score": score,
                    "Feedback": feedback
                })

                st.session_state.question_index += 1

                st.rerun()

            else:
                st.warning("Please enter your answer.")

    else:

        st.success("Interview Completed!")

        history = st.session_state.history

        df = pd.DataFrame(history)

        average = df["Score"].mean()

        st.metric(
            "Average Interview Score",
            f"{average:.1f}/100"
        )

        st.subheader("Performance Report")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.subheader("Question-wise Feedback")

        for i, item in enumerate(history):

            with st.expander(
                f"Question {i + 1} - Score: {item['Score']}/100"
            ):

                st.write("**Question:**")
                st.write(item["Question"])

                st.write("**Your Answer:**")
                st.write(item["Answer"])

                st.write("**AI Feedback:**")
                st.write(item["Feedback"])

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Interview Report",
            csv,
            "careercoach_report.csv",
            "text/csv"
        )

        if st.button("Restart Interview"):
            st.session_state.questions = []
            st.session_state.question_index = 0
            st.session_state.history = []
            st.rerun()

else:

    st.info(
        "Select your interview settings from the sidebar "
        "and click Start Interview."
    )

    st.subheader("What CareerCoach AI offers")

    col1, col2, col3 = st.columns(3)

    col1.metric("Interview Modes", "3")
    col2.metric("AI Feedback", "Yes")
    col3.metric("Voice Support", "Yes")
