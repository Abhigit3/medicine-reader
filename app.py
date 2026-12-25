
import streamlit as st
import cv2
import numpy as np

from pipeline import read_medicine


st.set_page_config(
    page_title="Smart Medicine Reader",
    page_icon="Medicine"
)

st.title("Smart Medicine Reader")
st.subheader("Medicine Information Assistant")

st.write(
    "Upload a clear photograph of your medicine strip."
)

uploaded_file = st.file_uploader(
    "Choose a medicine strip image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    st.image(
        uploaded_file,
        caption="Uploaded Medicine Strip",
        use_container_width=True
    )

    image_bytes = np.frombuffer(
        uploaded_file.getvalue(),
        np.uint8
    )

    image = cv2.imdecode(
        image_bytes,
        cv2.IMREAD_COLOR
    )

    if image is None:
        st.error("Could not read this image.")

    else:
        with st.spinner("Reading medicine strip..."):
            ocr_text, result = read_medicine(image)

        st.subheader("Medicine Information")

        if result is not None:

            medicine = result[0]

            st.success("Medicine identified")

            st.write("**Medicine name:**", medicine[1])
            st.write("**Known brands:**", medicine[2])
            st.write("**General purpose:**", medicine[3])

            st.caption(
                "General information only. Confirm the medicine "
                "identity and details using its packaging or a pharmacist."
            )

        else:
            st.warning("Medicine information unavailable.")

        with st.expander("View extracted OCR text"):
            st.text(ocr_text)

