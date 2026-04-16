"""
Blockchain Dashboard — entry point.

Run with:
    streamlit run app.py
"""

import streamlit as st

from modules.m1_pow_monitor import render as render_m1
from modules.m2_block_header import render as render_m2
from modules.m3_difficulty_history import render as render_m3
from modules.m4_ai_component import render as render_m4

st.set_page_config(
    page_title="Blockchain Dashboard",
    page_icon="⛓️",
    layout="wide",
)

st.title("⛓️ Blockchain Dashboard")
st.caption("European Valley — Blockchain Engineering Programme")

module = st.sidebar.selectbox(
    "Select module",
    [
        "M1 — PoW Monitor",
        "M2 — Block Header",
        "M3 — Difficulty History",
        "M4 — AI Component",
    ],
)

if module == "M1 — PoW Monitor":
    render_m1()
elif module == "M2 — Block Header":
    render_m2()
elif module == "M3 — Difficulty History":
    render_m3()
elif module == "M4 — AI Component":
    render_m4()
