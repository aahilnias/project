"""
pages/4_AI_Support.py - Chat with the website support assistant.
"""

import os
import streamlit as st

from app_model.support_chatbot import ask_support
from app_model.session import require_login

st.set_page_config(
    page_title="AI Support",
    page_icon="💬",
    layout="wide",
)

# Keep this line if the rest of your website requires users to log in.
require_login()


def find_api_key():
    """Load the API key without writing it directly in the code."""
    key = os.environ.get("AI_API_KEY")
    if key:
        return key

    try:
        return st.secrets["AI_API_KEY"]
    except Exception:
        return None


st.title("💬 AI Support")
st.caption("Ask questions about the Data Science, Cyber Security, and IT tabs.")

api_key = find_api_key()

if not api_key:
    st.info(
        "The chatbot needs an API key before it can answer.\n\n"
        "1. Create a Groq API key at https://console.groq.com/keys\n"
        "2. Add it to `.streamlit/secrets.toml` as AI_API_KEY.\n"
        "3. Save the file and restart Streamlit."
    )
    st.stop()

if "support_chat" not in st.session_state:
    st.session_state["support_chat"] = []

if st.button("Clear conversation"):
    st.session_state["support_chat"] = []
    st.rerun()

for message in st.session_state["support_chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask about one of the dashboard tabs...")

if question:
    st.session_state["support_chat"].append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    history = st.session_state["support_chat"][:-1]

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask_support(question, api_key, history)
        st.write(answer)

    st.session_state["support_chat"].append(
        {"role": "assistant", "content": answer}
    )
