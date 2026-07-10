import os
import streamlit as st
from PIL import Image

from chatbot import ask_ai
from vision import ask_image
from image_generator import create_image

st.set_page_config(
    page_title="AI Studio",
    page_icon="🤖",
    layout="wide"
)

os.makedirs("uploads", exist_ok=True)
os.makedirs("generated_images", exist_ok=True)

st.sidebar.title("🤖 AI Studio")

page = st.sidebar.radio(
    "Choose Module",
    [
        "Chat",
        "Vision",
        "Image Generator"
    ]
)

provider = st.sidebar.selectbox(
    "Choose Model",
    [
        "Gemini",
        "Hugging Face"
    ]
)

# ---------------- CHAT ----------------

if page == "Chat":

    st.title("🤖 AI Studio")

    prompt = st.text_input("Ask anything")

    if st.button("Send"):

        with st.spinner("Thinking..."):

            answer = ask_ai(
                prompt,
                provider
            )

        st.write(answer)

# ---------------- VISION ----------------

elif page == "Vision":

    st.title("🖼 Gemini Vision")

    uploaded_file = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    question = st.text_input(
        "Question",
        "Describe this image"
    )

    if uploaded_file:

        image = Image.open(uploaded_file)

        st.image(
            image,
            use_container_width=True
        )

        path = os.path.join(
            "uploads",
            uploaded_file.name
        )

        image.save(path)

        if st.button("Analyze"):

            with st.spinner("Analyzing..."):

                result = ask_image(
                    path,
                    question
                )

            st.write(result)

# ---------------- IMAGE GENERATOR ----------------

elif page == "Image Generator":

    st.title("🎨 AI Image Generator")

    prompt = st.text_area(
        "Image Prompt"
    )

    if st.button("Generate"):

        with st.spinner("Generating..."):

            image_path = create_image(prompt)

        if image_path:

            st.image(
                image_path,
                use_container_width=True
            )

            st.success(
                "Image Generated Successfully"
            )

        else:

            st.error(
                "Failed To Generate Image"
            )