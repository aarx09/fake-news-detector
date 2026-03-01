import streamlit as st
from main import process_input

st.set_page_config(page_title="AI Fake News Detector")

st.title("AI Fake News Detector")

user_input = st.text_area("Enter News Text or URL")

if st.button("Analyze"):

    if user_input.strip() == "":
        st.warning("Please enter some text or URL.")
    else:

        with st.spinner("Analyzing..."):

            result = process_input(user_input)

            st.success("Analysis Complete")

            st.metric("Credibility Score", result["final_score"])

            st.subheader("Claims Detected")
            st.write(result["claims"])

            st.subheader("Evidence Links")
            st.write(result["evidence_links"])

            st.subheader("AI Analysis")
            st.write(result["llm_analysis"])