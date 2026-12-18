from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
chat = client.chats.create(model="gemini-3.5-flash-lite", config={"system_instruction": "You're a study buddy. Give one small hint in one short sentence, never the full answer."})
while True:
    question = input("Ask me something: ")
    if question.lower() == "quit":
        break
    elif question.lower().startswith("quiz"):
        question = "Quiz me with one clear C++ question about " + question[5:] + ". When I answer, tell me if I'm right."
    response = chat.send_message(question)
    print(response.text)
