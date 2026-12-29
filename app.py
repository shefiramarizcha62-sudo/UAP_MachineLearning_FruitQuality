
import streamlit as st
from pathlib import Path

from dashboard.styles import load_css
from dashboard.sidebar import render_sidebar
from dashboard.header import render_header
from dashboard.pages.overview import render_overview
from dashboard.pages.prediction import render_prediction
from dashboard.pages.model import render_model
# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Fruit Quality AI Dashboard",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ==========================================
# PROJECT PATH
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent
TEST_DIR = ROOT_DIR / "data" / "test"


# ==========================================
# SESSION STATE
# ==========================================

DEFAULTS = {
    "page": "Overview",
    "sidebar_expanded": True,
    "dataset_menu_open": False,
    "dataset_panel_mode": None,
    "selected_fruit_image": None,
    "selected_test_image": None,
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# LOAD CSS
# ==========================================

load_css()


# ==========================================
# MAIN LAYOUT
# ==========================================

expanded = st.session_state.sidebar_expanded

if expanded:
    sidebar_col, content_col = st.columns(
        [0.23, 0.77],
        gap="small",
    )
else:
    sidebar_col, content_col = st.columns(
        [0.055, 0.945],
        gap="small",
    )


# ==========================================
# SIDEBAR
# ==========================================

with sidebar_col:
    render_sidebar(TEST_DIR)


# ==========================================
# MAIN CONTENT
# ==========================================

with content_col:
    render_header()
    current_page = st.session_state.page

    if current_page == "Overview":
        render_overview()

    elif current_page == "Prediction":
        render_prediction(TEST_DIR)

    elif current_page == "Model":
        render_model()