import streamlit as st
from app.core.database import init_db

st.set_page_config(
    page_title="AI Memory Companion",
    page_icon="🧠",
    layout="wide"
)

init_db()

st.title("🧠 AI Memory Companion")
st.caption("Personalized Long-Term Context Assistant")

tab1, tab2 = st.tabs(["💬 Chat", "🧠 Memory Viewer"])

with tab1:
    from app.ui.chat import render_chat
    render_chat()

with tab2:
    from app.ui.memory_viewer import render_memory_viewer
    render_memory_viewer()
