import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="교과 SURVIVOR · 웨이브", page_icon="🎮", layout="wide", initial_sidebar_state="collapsed")
st.markdown("<style>.stApp{background:#10131b}.block-container{max-width:1150px;padding-top:.5rem;padding-bottom:0}</style>", unsafe_allow_html=True)
components.html(Path(__file__).with_name("game.html").read_text(encoding="utf-8"), height=1100, scrolling=True)
