
import streamlit as st

st.set_page_config(
    page_title="Smart Medicine Reader",
    page_icon="💊"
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

    st.success("Image uploaded successfully!")
