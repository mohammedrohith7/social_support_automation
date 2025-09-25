# frontend/app.py

import streamlit as st
import requests
from PIL import Image

# --- API Configuration ---
API_URL = "http://127.0.0.1:8000/applications/submit"

# --- Page Configuration ---
st.set_page_config(
    page_title="DGE Social Support Assistant",
    page_icon="🇦🇪",
    layout="wide"
)

# --- Header Section ---
try:
    logo = Image.open("frontend/logo.png")
    col1, col2 = st.columns([1, 4])
    with col1:
        st.image(logo, width=150)
    with col2:
        st.title("DGE Social Support Assistant")
        st.subheader("Department of Government Enablement - Abu Dhabi")
except FileNotFoundError:
    st.title("DGE Social Support Assistant")
    st.subheader("Department of Government Enablement - Abu Dhabi")

st.divider()

# --- Main Application ---
st.header("Automated Application Assessment")
st.write(
    "Please upload all relevant application documents. The system will automatically "
    "extract the information, assess eligibility, and provide a preliminary recommendation."
)

uploaded_files = st.file_uploader(
    "Upload your documents (PDF, PNG, JPG, TXT)",
    accept_multiple_files=True,
    type=['pdf', 'png', 'jpg', 'jpeg', 'txt']
)

if st.button("Assess Application", type="primary"):
    if uploaded_files:
        with st.spinner("Processing your application... This may take a moment."):
            files_for_api = [
                ("files", (file.name, file.getvalue(), file.type)) for file in uploaded_files
            ]

            try:
                response = requests.post(API_URL, files=files_for_api)
                response.raise_for_status()
                result = response.json()

                # --- Display Results ---
                st.success("Your application has been processed successfully!")
                st.divider()

                st.subheader("Final Recommendation")
                st.info(result.get("recommendation", "No recommendation was generated."))

                st.subheader("Assessment Summary")
                
                # Use columns for a cleaner layout of metrics
                col1, col2 = st.columns(2)
                with col1:
                    decision = result.get("eligibility_assessment", {}).get("decision", "N/A")
                    st.metric(label="**Eligibility Decision**", value=decision)
                with col2:
                    score = result.get("eligibility_assessment", {}).get("confidence_score", 0)
                    st.metric(label="**Confidence Score**", value=f"{score:.2%}")

                with st.expander("See All Extracted Data"):
                    st.json(result.get("saved_data"))

            except requests.exceptions.RequestException as e:
                st.error(f"Could not connect to the backend service. Please ensure it is running. Error: {e}")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")
    else:
        st.warning("Please upload at least one document before submitting.")