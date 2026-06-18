import streamlit as st
from app.services.chain import chat
from app.memory.memory_manager import apply_memory_decay


def render_chat():
    st.subheader("💬 Chat")

    if "user_id" not in st.session_state:
        st.session_state.user_id = ""
    if "messages" not in st.session_state:
        st.session_state.messages = []

    with st.sidebar:
        st.markdown("### 👤 User Profile")
        user_id = st.text_input("Your Name / ID", value=st.session_state.user_id, placeholder="e.g. anil")
        if user_id != st.session_state.user_id:
            st.session_state.user_id = user_id
            st.session_state.messages = []
            if user_id:
                apply_memory_decay(user_id)

        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()

    if not st.session_state.user_id:
        st.info("Enter your name in the sidebar to start chatting.")
        return

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Talk to your memory companion..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = chat(st.session_state.user_id, prompt)
            st.markdown(reply)

        st.session_state.messages.append({"role": "assistant", "content": reply})
