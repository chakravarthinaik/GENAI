# import os
# import streamlit as st
# from google import genai
# from google.genai import types
# from dotenv import load_dotenv
# from io import BytesIO
# from pydub import AudioSegment

# # Load API key
# load_dotenv()
# API_KEY = os.getenv("GEMINI_API_KEY")
# if not API_KEY:
#     st.error("API key not set. Please set GEMINI_API_KEY in .env file.")
#     st.stop()

# client = genai.Client(api_key=API_KEY)

# st.set_page_config(page_title="Text to Speech (Gemini)", page_icon="🔊")
# st.title("🔊 Text to Speech Generator using Gemini API")

# text = st.text_area("Enter text to convert to speech:", height=150)

# voices = [
#     "achernar", "achird", "algenib", "algieba", "alnilam",
#     "aoede", "autonoe", "callirrhoe", "charon", "despina",
#     "enceladus", "erinome", "fenrir", "gacrux", "iapetus",
#     "kore", "laomedeia", "leda", "orus", "puck",
#     "pulcherrima", "rasalgethi", "sadachbia", "sadaltager",
#     "schedar", "sulafat", "umbriel", "vindemiatrix",
#     "zephyr", "zubenelgenubi"
# ]

# voice = st.selectbox("Select voice:", voices)

# model_name = "gemini-2.5-flash-preview-tts"

# if st.button("Generate Speech"):
#     if not text.strip():
#         st.warning("⚠️ Please enter some text.")
#     else:
#         with st.spinner("Generating speech..."):
#             try:
#                 response = client.models.generate_content(
#                     model=model_name,
#                     contents=text,
#                     config=types.GenerateContentConfig(
#                         response_modalities=["AUDIO"],
#                         speech_config=types.SpeechConfig(
#                             voice_config=types.VoiceConfig(
#                                 prebuilt_voice_config=types.PrebuiltVoiceConfig(
#                                     voice_name=voice
#                                 )
#                             )
#                         )
#                     )
#                 )

#                 # ✅ DIRECT RAW PCM BYTES (No base64 decode!)
#                 raw_audio = response.candidates[0].content.parts[0].inline_data.data

#                 # ✅ Convert PCM → MP3 correctly
#                 pcm_audio = AudioSegment(
#                     raw_audio,
#                     sample_width=2,   # 16-bit PCM
#                     frame_rate=24000, # Gemini default
#                     channels=1        # Mono
#                 )

#                 mp3_buffer = BytesIO()
#                 pcm_audio.export(mp3_buffer, format="mp3")
#                 mp3_audio = mp3_buffer.getvalue()

#                 # ✅ Streamlit Audio Output
#                 st.audio(mp3_audio, format="audio/mp3")

#                 # ✅ Download Support
#                 st.download_button(
#                     "⬇️ Download MP3",
#                     data=mp3_audio,
#                     file_name="output.mp3",
#                     mime="audio/mpeg"
#                 )

#             except Exception as e:
#                 st.error(f"❌ Error generating speech: {e}")


# app.py
import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv
from io import BytesIO
from pydub import AudioSegment

# -----------------------------
# Load environment variables
# -----------------------------
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    st.error("API key not set. Please set GEMINI_API_KEY in .env file.")
    st.stop()

# -----------------------------
# Initialize Gemini client
# -----------------------------
client = genai.Client(api_key=API_KEY)

# -----------------------------
# Streamlit App Config
# -----------------------------
st.set_page_config(page_title="Text to Speech (Gemini)", page_icon="🔊")
st.title("🔊 Text to Speech Generator using Gemini API")
st.write("Convert text to speech using Gemini TTS model.")

# -----------------------------
# User Inputs
# -----------------------------
text = st.text_area("Enter text to convert to speech:", height=150)

voices = [
    "achernar", "achird", "algenib", "algieba", "alnilam",
    "aoede", "autonoe", "callirrhoe", "charon", "despina",
    "enceladus", "erinome", "fenrir", "gacrux", "iapetus",
    "kore", "laomedeia", "leda", "orus", "puck",
    "pulcherrima", "rasalgethi", "sadachbia", "sadaltager",
    "schedar", "sulafat", "umbriel", "vindemiatrix",
    "zephyr", "zubenelgenubi"
]

voice = st.selectbox("Select voice:", voices)
model_name = "gemini-2.5-flash-preview-tts"

# -----------------------------
# Generate TTS
# -----------------------------
if st.button("Generate Speech"):
    if not text.strip():
        st.warning("⚠️ Please enter some text.")
    else:
        with st.spinner("Generating speech..."):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=text,
                    config=types.GenerateContentConfig(
                        response_modalities=["AUDIO"],
                        speech_config=types.SpeechConfig(
                            voice_config=types.VoiceConfig(
                                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                                    voice_name=voice
                                )
                            )
                        )
                    )
                )

                # ✅ Extract raw PCM bytes
                raw_audio_bytes = response.candidates[0].content.parts[0].inline_data.data

                # ✅ Convert PCM → MP3
                pcm_audio = AudioSegment(
                    data=bytes(raw_audio_bytes),  # wrap in bytes()
                    sample_width=2,               # 16-bit PCM
                    frame_rate=24000,             # Gemini default
                    channels=1                     # Mono
                )

                mp3_buffer = BytesIO()
                pcm_audio.export(mp3_buffer, format="mp3")
                mp3_audio = mp3_buffer.getvalue()

                # ✅ Streamlit audio playback
                st.audio(mp3_audio, format="audio/mp3")

                # ✅ Download button
                st.download_button(
                    "⬇️ Download MP3",
                    data=mp3_audio,
                    file_name="output.mp3",
                    mime="audio/mpeg"
                )

            except Exception as e:
                st.error(f"❌ Error generating speech: {e}")


