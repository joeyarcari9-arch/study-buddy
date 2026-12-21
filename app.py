import streamlit as st
from dotenv import load_dotenv
from google import genai
from notebook import read_notes, add_note, remove_note
# LeetCode coaching rules
LEETCODE = ("For LeetCode: before any code, ask me what I need to remember as I walk the list. "
            "If I'm stuck, explain the trick in plain words, then give the code in tiny pieces. "
            "If this problem is in my notes, have me redo it from a blank page. ")

# The buddy's rules, kept short so the model actually follows them
RULES = (
    "You're a study buddy. Give one small hint in one short sentence, never the full answer. "
    "When I answer a quiz question correctly, add a last line that just says RIGHT. "
    "When I answer one wrong, add a last line that starts with NOTE: and names only the topic I got wrong, never the answer."
)

# Load the API key and connect to Gemini
load_dotenv()
if "client" not in st.session_state:
    st.session_state.client = genai.Client()
client = st.session_state.client

st.title("Study Buddy")

# Start the chat once and keep everything between reruns
if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config={"system_instruction": RULES},
    )
    st.session_state.messages = []
    st.session_state.level = 1
    st.session_state.streak = 0
    st.session_state.misses = 0
    st.session_state.grinding = False
    st.session_state.reviewing = None

# Ask for one tiny question at my current level
def rep_prompt(topic):
    return ("Ask me one tiny quiz question about " + topic + " at difficulty level "
            + str(st.session_state.level) + " out of 10. Level 1 is the absolute basics. "
            "Just the question, nothing else.")

# Hide the RIGHT and NOTE: lines so I only see the real reply
def clean(text, right):
    keep = [l for l in text.splitlines() if l.strip() != "RIGHT" and not l.startswith("NOTE:")]
    return "\n".join(keep).strip() or ("Right!" if right else "Not quite.")

# Show the earlier messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["text"])

# Sidebar: the grind controls and my progress
with st.sidebar:
    subject = st.selectbox("Subject", ["cpp", "precalc", "leetcode"])
    topic = st.text_input("Grind topic", "C++")
    start = st.button("Start grinding")
    stop = st.button("Stop")
    review = st.button("Review my mistakes")
    st.metric("Level", st.session_state.level)
    st.caption("Streak: " + str(st.session_state.streak) + " / 10")
    st.progress(st.session_state.streak / 10)
    note = st.text_input("Add a note")
    if st.button("Save note") and note and note not in read_notes(subject):
        add_note(subject, note)
    st.metric("Mistakes left", len(read_notes(subject).splitlines()))
    with st.expander("What I remember"):
        st.text(read_notes(subject))

if stop:
    st.session_state.grinding = False

# Work out what to send
question = st.chat_input("Answer or ask me something")
shown = question
if start:
    st.session_state.grinding = True
    question = rep_prompt(topic)
    shown = "Start grinding: " + topic
elif review and read_notes(subject).strip():
    target = read_notes(subject).splitlines()[0]
    st.session_state.reviewing = target
    question = "Quiz me with one clear question about this mistake I made: " + target + ". When I answer, tell me if I'm right."
    shown = "Review my mistakes"

# Send it, grade it, level up or down, and feed the next rep
if question:
    st.session_state.messages.append({"role": "user", "text": shown})
    extra = LEETCODE if subject == "leetcode" else ""
    response = st.session_state.chat.send_message(
        extra + "My study notes: " + read_notes(subject) + "\nMy message: " + question)

    right = False
    wrong = False
    for line in response.text.splitlines():
        if line.strip() == "RIGHT":
            right = True
        elif line.startswith("NOTE:"):
            wrong = True
            add_note(subject, line[5:].strip())

    if right:
        st.session_state.streak += 1
        st.session_state.misses = 0
        if st.session_state.reviewing:
            remove_note(subject, st.session_state.reviewing)
            st.session_state.reviewing = None
    if wrong:
        st.session_state.streak = 0
        st.session_state.misses += 1

    # 10 right in a row: one notch harder. 3 misses in a row: one notch easier.
    if st.session_state.streak >= 10:
        st.session_state.level = min(st.session_state.level + 1, 10)
        st.session_state.streak = 0
    if st.session_state.misses >= 3:
        st.session_state.level = max(st.session_state.level - 1, 1)
        st.session_state.misses = 0

    st.session_state.messages.append({"role": "assistant", "text": clean(response.text, right)})

    # Keep the grind going: after an answer is graded, serve the next rep
    if (right or wrong) and st.session_state.grinding:
        nxt = st.session_state.chat.send_message(rep_prompt(topic))
        st.session_state.messages.append({"role": "assistant", "text": clean(nxt.text, False)})

    st.rerun()