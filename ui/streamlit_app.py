import streamlit as st
import requests

# Direct API endpoint (no secrets needed)
API_BASE = "http://localhost:8000/api"

st.title("Multilingual Query Handler")

query = st.text_area("Enter your question", height=120)

if st.button("Ask"):
    if not query.strip():
        st.warning("Please enter a query")
    else:
        with st.spinner("Contacting API..."):
            try:
                r = requests.post(f"{API_BASE}/query", json={"query": query})
                st.json(r.json())
            except Exception as e:
                st.error(f"Error contacting API: {e}")
