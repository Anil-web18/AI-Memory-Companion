import streamlit as st
from app.memory.memory_manager import get_all_memories, delete_memory, MEMORY_TYPES

TYPE_ICONS = {"fact": "📌", "preference": "❤️", "goal": "🎯", "habit": "🔄"}


def render_memory_viewer():
    st.subheader("🧠 Memory Viewer")

    user_id = st.session_state.get("user_id", "")
    if not user_id:
        st.info("Enter your name in the sidebar on the Chat page first.")
        return

    st.markdown(f"Showing memories for **{user_id}**")

    filter_type = st.selectbox("Filter by type", ["all"] + MEMORY_TYPES)

    memories = get_all_memories(user_id)
    if filter_type != "all":
        memories = [m for m in memories if m.memory_type == filter_type]

    if not memories:
        st.warning("No memories found.")
        return

    for m in memories:
        icon = TYPE_ICONS.get(m.memory_type, "🔹")
        with st.expander(f"{icon} [{m.memory_type.upper()}] {m.content[:80]}..."):
            st.write(f"**Content:** {m.content}")
            st.write(f"**Relevance Score:** {m.relevance_score:.2f}")
            st.write(f"**Created:** {m.created_at.strftime('%Y-%m-%d %H:%M')}")
            st.write(f"**Last Accessed:** {m.last_accessed.strftime('%Y-%m-%d %H:%M')}")
            if st.button("🗑️ Delete", key=f"del_{m.id}"):
                delete_memory(m.id, user_id)
                st.success("Memory deleted.")
                st.rerun()
