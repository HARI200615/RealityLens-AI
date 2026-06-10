import streamlit as st
from PIL import Image
from knowledge import knowledge_base
from objects import objects

st.set_page_config(
    page_title="RealityLens AI",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 RealityLens AI")
st.markdown("### Point. Understand. Learn.")

skill_mode = st.selectbox(
    "Choose Knowledge Level",
    ["Child", "Student", "Professional"]
)

uploaded_file = st.file_uploader(
    "Upload an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

    with col2:

        st.success("Object Detected")

        st.subheader("Hammer")

        if skill_mode == "Child":

            st.write(
                "A hammer is a tool used to hit nails into wood."
            )

        elif skill_mode == "Student":

            st.write(
                "A hammer is a hand tool used in construction and woodworking."
            )

        else:

            st.write(
                "A hammer converts human force into impact energy for fastening and demolition tasks."
            )

        st.subheader("Uses")

        st.write("""
        - Construction
        - Woodworking
        - Repairs
        """)

        st.subheader("Safety")

        st.write("""
        - Wear safety glasses
        - Check handle condition
        - Keep fingers clear
        """)