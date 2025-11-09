import os
import streamlit as st
from google import genai
from google.genai import types
import wave

from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
st.title("Speech to Text with Gemini LLM")

##Upload audio file
uploaded_file = st.file_uploader("Upload an audio file", type=["wav", "mp3", "flac"])
if uploaded_file:
    audio_data = uploaded_file.read()
    query = st.text_input("### Enter your prompt:", key="speech_to_text_prompt")
    if query:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[
                query,
                types.Part.from_bytes(
                data=audio_data,
                mime_type='audio/wav',
                )
            ]
            )

        st.write("### Transcription:")
        st.write(response.text)