import streamlit as st
from dotenv import load_dotenv
from google import genai
from notebook import read_notes, add_note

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
        config={"system_instruction": "You're a study buddy. Give one small hint in one short sentence, never the full answer. If I get something wrong, add a last line that starts with NOTE: and says in a few words what I got wrong. Never put the answer in the note. If I get a quiz answer right, add a last line that just says RIGHT."},
    )
    st.session_state.messages = []
    st.session_state.score = 0
# Show the earlier messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["text"])
# Sidebar for quiz mode
with st.sidebar:
    subject = st.selectbox("Subject", ["cpp", "precalc"])
    topic = st.text_input("Quiz topic", "C++")
    quiz = st.button("Quiz me")
    note = st.text_input("Add a note")
    if st.button("Save note") and note and note not in read_notes(subject):
        add_note(subject, note)
    st.subheader("What I remember")
    st.text(read_notes(subject))
    st.metric("Score", st.session_state.score)
# Get the question, send it, and show the answer
question = st.chat_input("Ask me something")
shown = question
if quiz:
    question = "Quiz me with one clear question about " + topic + ". When I answer, tell me if I'm right."
    shown = "Quiz me on " + topic
if question:
    st.chat_message("user").write(shown)
    response = st.session_state.chat.send_message("My study notes: " + read_notes(subject) + "\nMy message: " + question)
    for line in response.text.splitlines():
        if line.startswith("NOTE:"):
            add_note(subject, line[5:].strip())
        if line.strip() == "RIGHT":
            st.session_state.score += 1
    st.chat_message("assistant").write(response.text)
    st.session_state.messages.append({"role": "user", "text": shown})
    st.session_state.messages.append({"role": "assistant", "text": response.text})
    st.rerun()