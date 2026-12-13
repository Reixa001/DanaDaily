
import streamlit as st

from sidebar import init_app_state, render_sidebar
from dashboard import render_dashboard_page
from keuangan import show_keuangan
from tentang import render_tentang_page


# ======================== KONFIGURASI APLIKASI ========================
st.set_page_config(
    page_title="DanaDaily",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ======================== INISIALISASI APLIKASI ========================
init_app_state()


# ======================== SIDEBAR NAVIGASI ============================
render_sidebar()


# ======================== PEMANGGILAN HALAMAN =========================
active_page = st.session_state.active_page

if active_page == "Dashboard":
    render_dashboard_page()

elif active_page == "Keuangan":
    show_keuangan()

elif active_page == "Tentang Kami":
    render_tentang_page()
