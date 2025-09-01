import streamlit as st

st.title("🎮 Gamified Learning Platform")

questions = {
    "What is 2 + 2?": "4",
    "What is the capital of France?": "paris",
    "Who developed Python?": "guido van rossum"
}

score = 0
for q, ans in questions.items():
    user = st.text_input(q, key=q)
    if user:
        if user.strip().lower() == ans:
            st.success("✅ Correct!")
            score += 1
        else:
            st.error(f"❌ Wrong! Correct answer: {ans}")

st.write(f"🏆 Final Score: {score}/{len(questions)}")
