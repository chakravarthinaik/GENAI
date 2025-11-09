import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import base64

api_key = 'AIzaSyATswwJzy_RZQFexXgqWu_aztopfDWDbx8'

client = genai.Client(api_key=api_key)

st.title("Image Summarization with Gemini LLM")
st.write("Generate text based on a prompt using GenAI's text generation capabilities.")

file_uploader = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

if file_uploader:
    image = Image.open(file_uploader)
    buffered = BytesIO()
    image.save(buffered, format=image.format)
    img_bytes = buffered.getvalue()
    encoded_img = base64.b64encode(img_bytes).decode("utf-8")

    query = st.text_input("### Enter your prompt:", key="image_prompt")

    if query:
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
    
        st.image(image, caption="Uploaded Image")
        st.markdown("#### Generated Summary:")
        st.write(response.text) 


 




