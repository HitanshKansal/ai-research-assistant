import streamlit as st
from src.graph import graph

# -----------------------------
# Streamlit Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔎",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------
if "summary" not in st.session_state:
    st.session_state.summary = ""

# -----------------------------
# App Title
# -----------------------------
st.title("🔎 AI Research Assistant")

st.write(
    "Enter a topic and get a research summary using Gemini + LangGraph."
)

# -----------------------------
# User Input
# -----------------------------
topic = st.text_input(
    "Enter a research topic",
    placeholder="Example: Machine Learning"
)

# -----------------------------
# Buttons
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    research_clicked = st.button("🔍 Research", type="primary")

with col2:
    clear_clicked = st.button("🗑 Clear")

# -----------------------------
# Clear Button
# -----------------------------
if clear_clicked:
    st.session_state.summary = ""
    st.rerun()

# -----------------------------
# Research Button
# -----------------------------
if research_clicked:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:
        with st.spinner("Researching... Please wait..."):

            result = graph.invoke(
                {
                    "topic": topic,
                    "research": "",
                    "summary": ""
                }
            )

        summary = result.get("summary", "")

        # Gemini sometimes returns a list of text blocks.
        if isinstance(summary, list):

            text_parts = []

            for item in summary:
                if isinstance(item, dict) and item.get("type") == "text":
                    text_parts.append(item.get("text", ""))

            summary = "\n".join(text_parts)

        elif not isinstance(summary, str):
            summary = str(summary)

        st.session_state.summary = summary

# -----------------------------
# Display Research Report
# -----------------------------
if st.session_state.summary:

    st.success("Research completed!")

    st.markdown("## 📄 Research Report")

    st.markdown(st.session_state.summary)