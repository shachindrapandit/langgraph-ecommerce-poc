import streamlit as st
import requests

st.title("Ecommerce AI POC")

uploaded_file = st.file_uploader("Upload product image")
text = st.text_input("Enter product description")

if st.button("Analyze"):
    files = { "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
    data = {"text": text}

    response = requests.post("http://localhost:8000/analyze", files=files, data=data)

    st.write("Status:", response.status_code)

    try:
        st.json(response.json())
    except:
        st.write("Raw response:", response.text)