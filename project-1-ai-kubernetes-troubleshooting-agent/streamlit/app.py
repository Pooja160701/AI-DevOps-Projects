import requests
import streamlit as st

st.set_page_config(
    page_title="AI Kubernetes Troubleshooting Agent",
    layout="wide",
)

st.title("AI Kubernetes Troubleshooting Agent")

if st.button("Investigate Cluster"):

    with st.spinner("Running investigation..."):

        response = requests.post(
            "http://127.0.0.1:8000/investigate"
        )

        data = response.json()

    st.success("Investigation Complete")

    st.subheader("Pod")
    st.write(data["pod_name"])

    st.subheader("Root Cause")
    st.write(data["root_cause"])

    st.subheader("Confidence")
    st.write(f"{data['confidence']}%")

    st.subheader("Recommendation")
    st.write(data["recommendation"])

    st.subheader("Prevention")
    st.write(data["prevention"])