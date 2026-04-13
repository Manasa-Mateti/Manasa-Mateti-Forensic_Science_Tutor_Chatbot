import streamlit as st
from groq import Groq

# Hardcoded API key
GROQ_API_KEY = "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"

client = Groq(api_key=GROQ_API_KEY)

st.set_page_config(page_title="Forensic AI Chatbot")

st.title("Forensic Science AI Chatbot")
st.write("Ask forensic science related questions")

# user question
user_question = st.text_area("Ask your forensic science question")


def get_ai_response(question):

    prompt = f"""
    You are an expert forensic science tutor.
    Explain answers clearly for forensic science students.

    Question: {question}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


if st.button("Ask AI"):

    if not user_question:
        st.error("Please enter a question")

    else:
        answer = get_ai_response(user_question)

        st.success("AI Response")
        st.write(answer)