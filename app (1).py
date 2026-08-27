import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Docker: Zero to Pro",
    page_icon="🐳",
    layout="centered",
)

html_path = Path(__file__).parent / "docker-event-unbox.html"
html = html_path.read_text(encoding="utf-8")

st.components.v1.html(
    html,
    height=2200,
    scrolling=True,
)
