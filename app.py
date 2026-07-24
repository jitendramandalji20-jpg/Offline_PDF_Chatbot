import ollama
import streamlit as st
import PyPDF2

st.set_page_config(page_title="Offline PDF Chatbot")

st.title("📄 Offline PDF Chatbot")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    st.success("PDF Loaded Successfully!")

    question = st.text_input("Ask a question")

    if question:
       with st.spinner("Thinking..."):
         response = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role": "user",
                    "content": f"""
You are an AI assistant.

Answer the user's question only using the following PDF content.

PDF Content:
{text}

Question:
{question}
"""
                }
            ]
        )

    st.subheader("Answer")
    st.write(response["message"]["content"])