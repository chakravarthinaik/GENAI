import streamlit as st
import google.generativeai as genai

import time
import os
from dotenv import load_dotenv
load_dotenv()  # Loads variables from .env file
# Get API key from .env
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("❌ GEMINI_API_KEY not found. Please add it to your .env file.")
    st.stop()
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.0-flash")
st.title("🎬 Gemini Video to Text Generations")
st.write("Upload a video to get the **audio transcription with timestamps** and **visual scene descriptions**.")
uploaded_file = st.file_uploader("Upload your video file", type=["mp4", "mov", "avi", "mkv"])

if uploaded_file:
    # Save uploaded video temporarily
    temp_path = os.path.join("temp_video.mp4")
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    st.video(temp_path)
    st.info("📤 Uploading video to Gemini...")

    # Upload file to Gemini
    video_file = genai.upload_file(temp_path)
    st.success(f"File uploaded: {video_file.name}")

    # Wait for Gemini to activate the file
    st.info("⏳ Processing video, waiting for ACTIVE state...")
    progress_bar = st.progress(0)
    waited = 0
    while True:
        file_info = genai.get_file(video_file.name)
        if file_info.state.name == "ACTIVE":
            st.success("File is ACTIVE and ready for transcription!")
            break
        elif file_info.state.name == "FAILED":
            st.error("File processing failed.")
            st.stop()
        time.sleep(5)
        waited += 5
        progress_bar.progress(min(waited / 60, 1.0))  # Progress up to 1 minute 

    # Prompt for transcription
    prompt = (
        "Transcribe the video's audio into English text with timestamps for each spoken sentence. "
        "Also describe the key visual events, objects, and actions visible in the video."
    )

    st.info("⚙️ Generating transcription and visual description...")
    response = model.generate_content([file_info, prompt])

    # Display results
    st.subheader("🧾 Transcription and Visual Description")
    st.write(response.text)

    # Save to text file
    output_path = "video_transcription.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(response.text or "")

    st.download_button(
        label="📥 Download Transcription",
        data=response.text.encode("utf-8"),
        file_name="video_transcription.txt",
        mime="text/plain",
    )


# # videos can use for 10 minutes
# import streamlit as st
# import google.generativeai as genai
# import os, time
# from dotenv import load_dotenv

# # ==============================
# # 🔑 Load Gemini API Key
# # ==============================
# load_dotenv()
# api_key = os.getenv("GEMINI_API_KEY")

# if not api_key:
#     st.error("❌ Missing GEMINI_API_KEY in .env file.")
#     st.stop()

# genai.configure(api_key=api_key)
# model = genai.GenerativeModel("gemini-2.0-flash")

# # ==============================
# # 🎬 Streamlit UI
# # ==============================
# st.title("🎬 Gemini Video → Text Generator")
# st.write("Upload a video (up to **10 minutes**) to get **transcription with timestamps** and **visual scene descriptions**.")

# uploaded_file = st.file_uploader("📁 Upload video (MP4, MOV, AVI, MKV)", type=["mp4", "mov", "avi", "mkv"])

# if uploaded_file:
#     # Save uploaded video
#     video_path = "temp_video.mp4"
#     with open(video_path, "wb") as f:
#         f.write(uploaded_file.read())

#     st.video(video_path)
#     st.info("📤 Uploading video to Gemini servers...")

#     # Upload to Gemini
#     video = genai.upload_file(video_path)
#     st.success(f"Uploaded successfully: {video.name}")

#     # ==============================
#     # ⏳ Wait for video activation
#     # ==============================
#     st.info("Processing video... please wait (can take a few minutes for long videos).")
#     progress_bar = st.progress(0)
#     total_wait = 0
#     max_wait_time = 600  # ⏱️ up to 10 minutes (600 seconds) 60*10=6000 sec

#     while True:
#         info = genai.get_file(video.name)
#         if info.state.name == "ACTIVE":
#             st.success("Video is ACTIVE and ready!")
#             break
#         elif info.state.name == "FAILED":
#             st.error(" Video processing failed.")
#             st.stop()
#         elif total_wait > max_wait_time:
#             st.error("⌛ Timeout: Processing took too long (10+ minutes). Try a smaller file.")
#             st.stop()

#         time.sleep(5)
#         total_wait += 5
#         progress_bar.progress(min(total_wait / max_wait_time, 1.0))

#     # ==============================
#     # 🧠 Generate transcription + visuals
#     # ==============================
#     st.info("⚙️ Generating transcription and scene descriptions...")
#     prompt = (
#         "Transcribe the video's audio into English text with timestamps for each spoken segment. "
#         "Also describe important visual elements and actions in each scene clearly."
#     )

#     response = model.generate_content([info, prompt])

#     # ==============================
#     # 🧾 Display & Download Results
#     # ==============================
#     st.subheader("🧾 Full Transcription & Scene Description")
#     st.write(response.text)

#     # Save to text file
#     with open("video_transcription.txt", "w", encoding="utf-8") as f:
#         f.write(response.text or "")

#     st.download_button(
#         "📥 Download Transcription",
#         data=response.text.encode("utf-8"),
#         file_name="video_transcription.txt",
#         mime="text/plain",
#     )
