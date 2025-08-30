import streamlit as st
from utils.pdf_processor import extract_text_from_pdf, chunk_text
from utils.vector_store import SemanticSearch
from utils.qa_engine import beginner_answer, ask_watson

st.set_page_config(page_title="📚 StudyMate", layout="wide")
st.title("📖 StudyMate — AI Study Assistant")

with st.sidebar:
    st.header("🔐 Model Settings")
    use_watson = st.toggle("Use IBM Watsonx (advanced)", value=False, help="Turn on to generate answers with Mixtral on IBM. Off = Beginner Mode.")
    api_key = st.text_input("IBM Watsonx API Key", type="password", help="Only needed if toggle is ON")
    project_id = st.text_input("IBM Watsonx Project ID", help="Only needed if toggle is ON")
    top_k = st.slider("Retrieved chunks", min_value=1, max_value=8, value=3)

st.subheader("1) Upload PDFs")
uploaded_files = st.file_