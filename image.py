import streamlit as st
from google import genai
from google.genai import types

st.title("Image captions")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png", "webp"]
)

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
    image_bytes = uploaded_file.read()

    client = genai.Client(api_key="AIzaSyBDdEX4c62e2S6yGVBh0Rs_0ytg1xJCPp0")

    if st.button("Generate Caption"):
        with st.spinner("Generating caption..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=uploaded_file.type
                    ),
                    """Caption this image.
                    Given full short and symply word with symbols ,included some points"""
                ]
            )

        st.success("Caption:")
        st.write(response.text)
