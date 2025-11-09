import streamlit as st
from google import genai
from google.genai import types

from PIL import Image
from io import BytesIO
import base64

api_key = 'AIzaSyCr_eR7hchJ02RMwyGrAPQ8c_Y2B8gc1oc'

client = genai.Client(api_key=api_key)

st.title("Image Generation")
st.write("Generate text based on a prompt using GenAI's text generation capabilities.")

st.write("### Enter your prompt:")

query = st.text_input("Prompt", key="image_prompt")

if query:
    response = client.models.generate_content(
        model="gemini-2.0-flash-preview-image-generation",
        contents=query,
        config=types.GenerateContentConfig(
        response_modalities=['TEXT', 'IMAGE']
        )
    )

    for part in response.candidates[0].content.parts:
        if part.text is not None:
            st.write(part.text)
        elif part.inline_data is not None:
            image = Image.open(BytesIO((part.inline_data.data)))
            st.image(image, caption="Generated Image")





