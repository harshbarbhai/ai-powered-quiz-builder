import streamlit as st
from quiz_generator import generate_quiz

# Page Configuration
st.set_page_config(
    page_title="AI Powered Knowledge Quiz Builder",
    page_icon="🧠",
    layout="centered"
)

# Title
st.title("🧠 AI Powered Knowledge Quiz Builder")
st.write("Generate a 5-question quiz using Llama 3")

# Topic Input
topic = st.text_input(
    "Enter Quiz Topic",
    placeholder="Example: Machine Learning"
)

# Generate Quiz Button
if st.button("Generate Quiz"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")

    else:
        with st.spinner("Generating quiz using Llama 3..."):

            quiz = generate_quiz(topic)

            if quiz:
                st.session_state.quiz = quiz
                st.session_state.submitted = False
            else:
                st.error("Failed to generate quiz. Check your API key and terminal logs.")

# Display Quiz
if "quiz" in st.session_state:

    st.header("Quiz Questions")

    for i, q in enumerate(st.session_state.quiz):

        st.subheader(f"Question {i + 1}")
        st.write(q["question"])

        options = [
            f"A. {q['options']['A']}",
            f"B. {q['options']['B']}",
            f"C. {q['options']['C']}",
            f"D. {q['options']['D']}"
        ]

        st.radio(
            "Choose your answer:",
            options,
            key=f"q{i}"
        )

    # Submit Quiz Button
    if st.button("Submit Quiz"):

        score = 0

        for i, q in enumerate(st.session_state.quiz):

            selected_option = st.session_state[f"q{i}"]

            # Extract option letter (A/B/C/D)
            user_answer = selected_option[0]

            if user_answer == q["answer"]:
                score += 1

        st.session_state.score = score
        st.session_state.submitted = True

# Show Results
if st.session_state.get("submitted", False):

    st.success(
        f"🎯 Your Score: {st.session_state.score}/5"
    )

    st.header("Correct Answers")

    for i, q in enumerate(st.session_state.quiz):

        st.write(
            f"**Question {i + 1}:** "
            f"{q['answer']} - {q['options'][q['answer']]}"
        )