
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

# LANGUAGE SELECTION

language = st.selectbox(
    "Select Language / மொழியைத் தேர்ந்தெடுக்கவும்",
    ["English", "தமிழ்"]
)

is_tamil = language == "தமிழ்"

# INTERFACE TEXT

if is_tamil:
    title = "ஸ்மார்ட் மருந்து வாசிப்பான்"
    subtitle = "மருந்து தகவல் உதவியாளர்"
    instructions = "மருந்து அட்டையின் தெளிவான புகைப்படத்தை பதிவேற்றவும்."
    upload_label = "மருந்து அட்டை படத்தைத் தேர்ந்தெடுக்கவும்"
    uploaded_caption = "பதிவேற்றப்பட்ட மருந்து அட்டை"
    reading = "மருந்து அட்டை வாசிக்கப்படுகிறது..."
    medicine_heading = "மருந்து தகவல்"
    identified = "மருந்து அடையாளம் காணப்பட்டது"
    medicine_name = "மருந்தின் பெயர்:"
    brands = "அறியப்பட்ட வணிகப் பெயர்கள்:"
    purpose = "பொதுவான பயன்பாடு:"
    general_warning = (
        "இது பொதுவான தகவல் மட்டுமே. மருந்தின் அடையாளத்தையும் "
        "விவரங்களையும் அதன் அட்டை அல்லது மருந்தாளரிடம் உறுதிப்படுத்தவும்."
    )
    unavailable = "மருந்து தகவல் கிடைக்கவில்லை."
    expiry_heading = "காலாவதி தகவல்"
    detected_expiry = "கண்டறியப்பட்ட காலாவதி தேதி:"
    expired = "நிலை: காலாவதியானது"
    expiring_soon = "நிலை: விரைவில் காலாவதியாகும்"
    not_expired = "நிலை: காலாவதியாகவில்லை"
    status_error = "காலாவதி நிலையை கணக்கிட முடியவில்லை."
    verify = "அட்டையில் உள்ள EXP தேதியுடன் கண்டறியப்பட்ட தேதியைச் சரிபார்க்கவும்."
    expiry_unavailable = "காலாவதி தேதி கிடைக்கவில்லை."
    safety_warning = (
        "பாதுகாப்பிற்காக, மருந்தைப் பயன்படுத்துவதற்கு முன் "
        "அசல் அட்டையில் உள்ள காலாவதி தேதியைச் சரிபார்க்கவும் "
        "அல்லது மருந்தாளரிடம் ஆலோசனை பெறவும்."
    )
    ocr_heading = "பிரித்தெடுக்கப்பட்ட OCR உரையைக் காண்க"
    image_error = "இந்தப் படத்தைப் படிக்க முடியவில்லை."

else:
    title = "Smart Medicine Reader"
    subtitle = "Medicine Information Assistant"
    instructions = "Upload a clear photograph of your medicine strip."
    upload_label = "Choose a medicine strip image"
    uploaded_caption = "Uploaded Medicine Strip"
    reading = "Reading medicine strip..."
    medicine_heading = "Medicine Information"
    identified = "Medicine identified"
    medicine_name = "Medicine name:"
    brands = "Known brands:"
    purpose = "General purpose:"
    general_warning = (
        "General information only. Confirm medicine identity "
        "and details using its packaging or a pharmacist."
    )
    unavailable = "Medicine information unavailable."
    expiry_heading = "Expiry Information"
    detected_expiry = "Detected expiry date:"
    expired = "Status: Expired"
    expiring_soon = "Status: Expiring soon"
    not_expired = "Status: Not expired"
    status_error = "Could not calculate expiry status."
    verify = "Verify the detected date against the printed EXP label."
    expiry_unavailable = "Expiry date not available."
    safety_warning = (
        "For safety, check the expiry date on the original "
        "packaging or consult a pharmacist before using the medicine."
    )
    ocr_heading = "View extracted OCR text"
    image_error = "Could not read this image."

# APPLICATION INTERFACE

st.title(title)
st.subheader(subtitle)

st.write(instructions)

uploaded_file = st.file_uploader(
    upload_label,
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    st.image(
        uploaded_file,
        caption=uploaded_caption,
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
        st.error(image_error)

    else:

        with st.spinner(reading):
            ocr_text, result = read_medicine(image)
            expiry = read_expiry(image)

        # MEDICINE INFORMATION

        st.subheader(medicine_heading)

        if result is not None:

            medicine = result[0]

            st.success(identified)

            if is_tamil:
                st.write(medicine_name, medicine[4] or medicine[1])
                st.write(brands, medicine[2])
                st.write(purpose, medicine[5] or medicine[3])
            else:
                st.write(medicine_name, medicine[1])
                st.write(brands, medicine[2])
                st.write(purpose, medicine[3])

            st.caption(general_warning)

        else:

            st.warning(unavailable)

        # EXPIRY INFORMATION

        st.divider()

        st.subheader(expiry_heading)

        if expiry:

            status = get_expiry_status(expiry)

            st.write(detected_expiry, expiry)

            if status == "Expired":
                st.error(expired)

            elif status == "Expiring soon":
                st.warning(expiring_soon)

            elif status == "Not expired":
                st.success(not_expired)

            else:
                st.warning(status_error)

            st.caption(verify)

        else:

            st.warning(expiry_unavailable)
            st.info(safety_warning)

        # OCR TEXT

        with st.expander(ocr_heading):
            st.text(ocr_text)
