import streamlit as st
import os
from dotenv import load_dotenv

import google.generativeai as genai

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

st.title("💬 Simple Gemini Chatbot")

# User input

prompt = st.text_input("Ask the chatbot something:")

if prompt:
    try:
        response = genai.GenerativeModel("gemini-2.5-pro").generate_content(prompt)
        st.write(response.text)
    except Exception as e:
        st.error(f"Model error: {e}")

# import streamlit as st
# import os
# from dotenv import load_dotenv
# import google.generativeai as genai

# # Load API key from .env
# load_dotenv()
# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# st.title("💬 Gemini Chatbot")

# prompt = st.text_input("Ask the chatbot something:")
# if prompt:
#     try:
#         response = genai.chat(
#             model="gemini-1.5-flash-001",
#             messages=[{"author": "user", "content": prompt}]
#         )
#         st.write(response.last.content)
#     except Exception as e:
#         st.error(f"Model error: {e}")

