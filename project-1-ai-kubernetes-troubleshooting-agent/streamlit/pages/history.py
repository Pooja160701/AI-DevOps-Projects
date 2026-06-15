import requests
import streamlit as st

st.title("Incident History")

response = requests.get(
    "http://127.0.0.1:8000/history"
)

data = response.json()

st.dataframe(data)