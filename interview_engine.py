
import os
import random

import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

try:
    from google import genai
except ImportError:
    genai = None


QUESTION_BANK = {

    "Python Developer": {
        "Technical": [
            "What is Python?",
            "Explain the difference between list and tuple.",
            "What are Python decorators?",
            "Explain OOP concepts in Python.",
            "What is exception handling?",
            "What is the difference between a list and dictionary?",
            "Explain inheritance in Python.",
            "What are lambda functions?",
            "What is file handling?",
            "Explain Python libraries."
        ],
        "HR": [
            "Tell me about yourself.",
            "What are your strengths?",
            "Why should we hire you?",
            "What are your career goals?",
            "How do you handle challenges?"
        ]
    },

    "Java Developer": {
        "Technical": [
            "What is Java?",
            "Explain OOP concepts.",
            "What is JVM?",
            "What is inheritance?",
            "Difference between JDK and JRE.",
            "Explain exception handling.",
            "What is multithreading?",
            "What is polymorphism?",
            "What is an interface?",
            "Explain collections in Java."
        ],
        "HR": [
            "Tell me about yourself.",
            "Why do you want to become a Java developer?",
            "What are your strengths?",
            "Where do you see yourself in five years?",
            "Why should we hire you?"
        ]
    },

    "AI/ML Engineer": {
        "Technical": [
            "What is Artificial Intelligence?",
            "What is Machine Learning?",
            "Explain supervised learning.",
            "What is unsupervised learning?",
            "What is overfitting?",
            "Explain neural networks.",
            "What is regression?",
            "What is classification?",
            "Explain decision trees.",
            "What is natural language processing?"
        ],
        "HR": [
            "Tell me about yourself.",
            "Why are you interested in AI?",
            "What are your strengths?",
            "How do you handle difficult tasks?",
            "What are your career goals?"
        ]
    },

    "Web Developer": {
        "Technical": [
            "What is HTML?",
            "Explain CSS.",
            "What is JavaScript?",
            "What is responsive web design?",
            "What is the DOM?",
            "Explain HTTP.",
            "What is a database?",
            "What is PHP?",
            "What is frontend development?",
            "What is backend development?"
        ],
        "HR": [
            "Tell me about yourself.",
            "Why do you want this position?",
            "What are your strengths?",
            "Describe your project experience.",
            "Where do you see yourself in five years?"
        ]
    },

    "Data Analyst": {
        "Technical": [
            "What is data analysis?",
            "What is Pandas?",
            "Explain NumPy.",
            "What is data cleaning?",
            "What is data visualization?",
            "What is SQL?",
            "What is correlation?",
            "Explain mean, median and mode.",
            "What is a dashboard?",
            "What is exploratory data analysis?"
        ],
        "HR": [
            "Tell me about yourself.",
            "Why did you choose data analytics?",
            "What are your strengths?",
            "How do you solve problems?",
            "What are your career goals?"
        ]
    },

    "Software Engineer": {
        "Technical": [
            "What is software engineering?",
            "Explain SDLC.",
            "What is object-oriented programming?",
            "What is debugging?",
            "What is an algorithm?",
            "Explain data structures.",
            "What is database management?",
            "What is version control?",
            "What is software testing?",
            "What is an API?"
        ],
        "HR": [
            "Tell me about yourself.",
            "Why do you want to become a software engineer?",
            "What are your strengths?",
            "How do you work in a team?",
            "What are your career goals?"
        ]
    }
}


def get_questions(role, interview_type, difficulty, count):

    role_questions = QUESTION_BANK.get(
        role,
        QUESTION_BANK["Python Developer"]
    )

    if interview_type == "Mixed":

        pool = (
            role_questions["Technical"]
            + role_questions["HR"]
        )

    else:

        pool = role_questions[interview_type]

    selected = random.sample(
        pool,
        min(count, len(pool))
    )

    return selected


def evaluate_answer(question, answer):

    if not answer.strip():
        return 0, {}

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    try:

        matrix = vectorizer.fit_transform(
            [question, answer]
        )

        similarity = cosine_similarity(
            matrix[0:1],
            matrix[1:2]
        )[0][0]

    except ValueError:

        similarity = 0

    words = answer.split()

    word_score = min(
        len(words) / 50,
        1
    )

    score = (
        similarity * 70
        + word_score * 30
    )

    score = round(
        min(score, 100),
        2
    )

    details = {
        "Similarity": round(similarity * 100, 2),
        "Answer Length": len(words)
    }

    return score, details


def get_ai_feedback(question, answer, role):

    api_key = os.getenv("GEMINI_API_KEY")

    if genai and api_key:

        try:

            client = genai.Client(
                api_key=api_key
            )

            prompt = f"""
            You are a professional interview coach.

            Job Role: {role}

            Interview Question:
            {question}

            Candidate Answer:
            {answer}

            Evaluate the answer and provide:

            1. What was good.
            2. What needs improvement.
            3. Missing important points.
            4. A suggested better answer.
            5. One practical improvement tip.

            Be encouraging and constructive.
            Do not assume information that the candidate
            has not provided.
            """

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return response.text or "No feedback generated."

        except Exception as e:

            return f"AI feedback unavailable. Error: {e}"

    return (
        "Your answer has been evaluated using local NLP. "
        "Try including relevant concepts, clear explanations, "
        "and practical examples. Connect Gemini API for "
        "detailed AI feedback."
    )
