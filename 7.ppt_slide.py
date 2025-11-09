# import os
# import streamlit as st
# from google import genai
# from google.genai import types
# from dotenv import load_dotenv

# load_dotenv()

# client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

# text = "gen ai ppt"

# st.title("PPT Contents Generation with Gemini LLM")
# st.write("You are an expert in helping people to answer thier queries.")

# query = st.text_input("### Enter your prompt:", key="text_prompt")

# if query != "exit":
#     response = client.models.generate_content(
#             model='gemini-2.5-flash', contents=query
#     )

#     text += response.text
#     with open("output.txt", "a") as f:
#         f.write(text)


#     st.markdown(response.text)

import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv
from pptx import Presentation
from pptx.util import Inches
# pip install python-pptx


# Load API key
load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

st.title("PPT Contents Generation with Gemini LLM")
st.write("You are an expert in helping people to answer their queries.")

# --- User input ---
query = st.text_input("### Enter your prompt:", key="text_prompt")

if query:
    # --- Generate content from Gemini LLM ---
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=query
    )

    st.markdown("**Generated Content:**")
    st.write(response.text)

    # --- Create PPT ---
    prs = Presentation()
    slide_layout = prs.slide_layouts[1]  # Title + content layout
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = "Generated PPT"
    slide.placeholders[1].text = response.text

    # Save PPT to a file
    ppt_file = "generated_ppt.pptx"
    prs.save(ppt_file)

    # --- Provide download button ---
    with open(ppt_file, "rb") as f:
        st.download_button(
            label="Download PPT",
            data=f,
            file_name="generated_ppt.pptx",
            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
        )
