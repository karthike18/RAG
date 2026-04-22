import streamlit as st
from src.ingestion.loader import load_pdf
from src.ingestion.splitter import split_text
from src.embedding.embedder import get_embeddings
from src.vectorstore.db import store_embeddings
from src.pipeline.rag_pipeline import rag_pipeline

st.title("📄 Hybrid RAG with Gemini")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    text = load_pdf(uploaded_file)
    chunks = split_text(text)
    embeddings = get_embeddings(chunks)
    store_embeddings(chunks, embeddings)

    st.success("PDF processed!")

query = st.text_input("Ask a question:")

if query:
    response = rag_pipeline(query)
    st.write(response)