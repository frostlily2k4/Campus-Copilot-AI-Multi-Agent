import streamlit as st
from coordinator import route_request

st.set_page_config(
    page_title="Campus Copilot",
    page_icon="🎓",
    layout="wide"
)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.title("🎓 Campus Copilot")

    st.markdown("### AI Agents")

    st.success("📘 Learning Agent")
    st.info("📅 Planner Agent")
    st.warning("📄 Resume Agent")

    st.divider()

    st.markdown("### About")

    st.write(
        """
Campus Copilot is a Multi-Agent AI Assistant
built using Google Gemini.

It helps students with:

• Learning

• Study Plans

• Resume Improvement
"""
    )

# ---------- MAIN ----------

st.title("🎓 Campus Copilot")

st.caption("AI Multi-Agent Student Success Platform")

question = st.text_area(
    "Ask anything",
    placeholder="Example: Explain Machine Learning"
)

if st.button("🚀 Ask AI"):

    if question:

        with st.spinner("Thinking..."):

            answer = route_request(question)

        st.success("Response")

        st.write(answer)