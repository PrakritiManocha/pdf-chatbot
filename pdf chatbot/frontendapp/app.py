import streamlit as st
import requests
from queue import Empty
import time

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="PDF Chat Assistant", layout="wide")
st.title("PDF Chat Assistant")

# Session state for uploaded PDFs & chat history
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Upload PDFs
uploaded_file = st.file_uploader("Upload PDF", type="pdf")
if uploaded_file is not None:
    files = {"file": uploaded_file}
    response = requests.post(f"{API_URL}/upload-pdf/", files=files)
    st.session_state.uploaded_files.append(uploaded_file.name)
    st.success(f"Uploaded: {uploaded_file.name}")
    st.write(response.json())

st.subheader("Uploaded PDFs")
st.write(st.session_state.uploaded_files)

# Query input
query_text = st.text_input("Ask something from uploaded PDFs:")

if st.button("Query") and query_text:
    st.session_state.chat_history.append(("User", query_text))
    chat_box = st.empty()
    
    # Call backend to get FAISS results
    # For prototype, simulate streaming using Python function
    from backend.app.tasks import query_pdf_stream
    queue = query_pdf_stream(query_text)
    
    response_text = ""
    while True:
        try:
            token = queue.get(timeout=1)
            if token is None:
                break
            response_text += token + " "
            chat_box.text_area("AI Response", response_text, height=300)
        except Empty:
            break
    
    st.session_state.chat_history.append(("AI", response_text))
    
# Show chat history
st.subheader("Chat History")
for sender, msg in st.session_state.chat_history:
    st.markdown(f"**{sender}:** {msg}")
