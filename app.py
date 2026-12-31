
import streamlit as st
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="CivicLens | AI Civic Intelligence",
    page_icon="🏙️",
    layout="wide"
)

# Application title
st.title("🏙️ CivicLens")
st.subheader("AI-Powered Civic Issue Detection Platform")

st.write(
    "Helping identify and understand civic infrastructure "
    "problems through Artificial Intelligence."
)

st.divider()

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Reported Issues", "0")
col2.metric("Resolved Issues", "0")
col3.metric("AI Detection", "Coming Soon")

st.divider()

# Issue reporting
st.header("📍 Report a Civic Issue")

issue_type = st.selectbox(
    "Select the issue category",
    [
        "Pothole",
        "Garbage Accumulation",
        "Waterlogging",
        "Road Damage",
        "Other"
    ]
)

location = st.text_input(
    "Enter the issue location",
    placeholder="Example: Hyderabad, Telangana"
)

description = st.text_area(
    "Describe the issue",
    placeholder="Describe what you observed..."
)

uploaded_file = st.file_uploader(
    "Upload an image of the civic issue",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    st.image(
        uploaded_file,
        caption="Uploaded civic issue image",
        use_container_width=True
    )

if st.button("Generate Preliminary Report"):

    if not location.strip():
        st.warning("Please enter the issue location.")

    elif not uploaded_file:
        st.warning("Please upload an image.")

    else:
        st.success("Report created successfully!")

        st.subheader("Civic Issue Report")

        st.write("**Issue:**", issue_type)
        st.write("**Location:**", location)
        st.write("**Description:**", description or "Not provided")
        st.write(
            "**Submitted at:**",
            datetime.now().strftime("%d-%m-%Y %H:%M")
        )

        st.info(
            "This is a preliminary user-submitted report. "
            "AI-based image detection will be integrated "
            "in the next development milestone."
        )

st.divider()

st.caption(
    "CivicLens | AI/ML Engineering Project | Under Development"
)
