# Study Buddy

A web chat app that helps you study C++ with hints instead of full answers.

## Features
- Gives one short hint at a time, not the answer
- Remembers the conversation
- Quiz mode: pick a topic and get tested

## Built with
Python, Streamlit, Google Gemini API

## Run it
1. pip install streamlit google-genai python-dotenv
2. Add your Gemini key to a .env file as GEMINI_API_KEY
3. python -m streamlit run app.py