

import streamlit as st
import cv2
import numpy as np

from pipeline import (
    read_medicine,
    read_expiry,
    get_expiry_status
)

st.set_page_config(
    page_title="Smart Medicine Reader",
    page_icon="Medicine"
)

st.title("Smart Medicine Reader")
st.subheader("Medicine Information Assistant")

st.write("Upload a clear photograph of your medicine strip.")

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
            expiry = read_expiry(image)

        # MEDICINE INFORMATION

        st.subheader("Medicine Information")

        if result is not None:

            medicine = result[0]

            st.success("Medicine identified")

            st.write("**Medicine name:**", medicine[1])
            st.write("**Known brands:**", medicine[2])
            st.write("**General purpose:**", medicine[3])

            st.caption(
                "General information only. Confirm medicine identity "
                "and details using its packaging or a pharmacist."
            )

        else:

            st.warning("Medicine information unavailable.")

        # EXPIRY INFORMATION

        st.divider()

        st.subheader("Expiry Information")

        if expiry:

            status = get_expiry_status(expiry)

            st.write("**Detected expiry date:**", expiry)

            if status == "Expired":

                st.error("Status: Expired")

            elif status == "Expiring soon":

                st.warning("Status: Expiring soon")

            elif status == "Not expired":

                st.success("Status: Not expired")

            else:

                st.warning("Could not calculate expiry status.")

            st.caption(
                "Verify the detected date against the printed EXP label."
            )

        else:

            st.warning("Expiry date not available.")

            st.info(
                "For safety, check the expiry date on the original "
                "packaging or consult a pharmacist before using "
                "the medicine."
            )

        # OCR TEXT

        with st.expander("View extracted OCR text"):

            st.text(ocr_text)