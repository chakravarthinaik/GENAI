import os
import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import base64
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

st.title("Document/Image Data Extractor with Gemini LLM")

uploaded_file = st.file_uploader("Upload a PDF or Image", type=["pdf", "png", "jpg", "jpeg"])

if uploaded_file:
    file_type = uploaded_file.type
    if file_type == "application/pdf":
        # Read PDF as bytes
        pdf_bytes = uploaded_file.read()
        # Gemini expects base64 encoded content for binary files
        #encoded_pdf = base64.b64encode(pdf_bytes).decode("utf-8")
    elif file_type.startswith("image/"):
        image = Image.open(uploaded_file)
        buffered = BytesIO()
        image.save(buffered, format=image.format)
        img_bytes = buffered.getvalue()

    query = st.text_input("### Enter your prompt:", key="extract_prompt")

    if query:
        if file_type == "application/pdf":
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                types.Part.from_bytes(
                    data=pdf_bytes,
                    mime_type='application/pdf',
                    ),
            query
            ]
            )
            st.markdown("#### Extracted Data:")
            st.write(response.text)
        elif file_type.startswith("image/"):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                types.Part.from_bytes(
                    data=img_bytes,
                    mime_type='image/jpeg',
                    ),
            query
            ]
            )
            st.image(image, caption="Uploaded Image", use_column_width=True)
            st.markdown("#### Extracted Data:")
            st.write(response.text)
else:
    st.error("Unsupported file type. Please upload a PDF or image file.")