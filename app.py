import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load the API key and connect to Gemini
load_dotenv()
if "client" not in st.session_state:
    st.session_state.client = genai.Client()
client = st.session_state.client

st.title("Study Buddy")
# Start the chat once and keep it between reruns
if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config={"system_instruction": "You're a study buddy. Give one small hint in one short sentence, never the full answer."},
    )
    st.session_state.messages = []
# Show the earlier messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["text"])
# Get the question, send it, and show the answer
question = st.chat_input("Ask me something")
if question:
    st.chat_message("user").write(question)
    response = st.session_state.chat.send_message(question)
    st.chat_message("assistant").write(response.text)
    st.session_state.messages.append({"role": "user", "text": question})
    st.session_state.messages.append({"role": "assistant", "text": response.text})