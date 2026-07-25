import streamlit as st

from core.config import APP_NAME, APP_DESCRIPTION
from core.llm import DocBuddyLLM


# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🤖",
    layout="wide",
)

st.title(f"🤖 {APP_NAME}")
st.caption(APP_DESCRIPTION)


# -------------------------------
# Initialize LLM
# -------------------------------

if "llm" not in st.session_state:
    st.session_state.llm = DocBuddyLLM()

if "messages" not in st.session_state:
    st.session_state.messages = []


# -------------------------------
# Display Previous Messages
# -------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# -------------------------------
# User Input
# -------------------------------

question = st.chat_input("Ask DocBuddy...")

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.spinner("Thinking..."):

        answer = st.session_state.llm.ask(question)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):
        st.markdown(answer)