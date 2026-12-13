import streamlit as st

# ----------------------------- INISIALISASI STATE ----------------------------
def init_app_state():
    """Menyiapkan state halaman aktif dan mode gelap/terang secara global."""
    if "active_page" not in st.session_state:
        st.session_state.active_page = "Dashboard"
    if "dark_mode" not in st.session_state:
        st.session_state.dark_mode = False


def get_theme_colors():
    """Mengembalikan palet warna sesuai status Mode Gelap atau Mode Terang."""
    init_app_state()
    if st.session_state.dark_mode:
        return {
            "bg_app": "#0f172a",
            "bg_card": "#1e293b",
            "text_main": "#f1f5f9",
            "text_muted": "#94a3b8",
            "sidebar_bg": "linear-gradient(180deg, #1e293b 0%, #0f172a 100%)",
            "card_blue": "#1e3a8a",
            "card_pink": "#831843",
            "card_soft": "#172554",
            "card_text": "#f8fafc",
            "border_col": "#334155",
            "hero_bg": "linear-gradient(135deg, #1e3a8a 0%, #1e293b 100%)",
        }
    return {
        "bg_app": "#f6f8fc",
        "bg_card": "#ffffff",
        "text_main": "#172033",
        "text_muted": "#64748b",
        "sidebar_bg": "linear-gradient(180deg, #4779ed 0%, #3b6ce0 100%)",
        "card_blue": "#a9dcf8",
        "card_pink": "#f8bdca",
        "card_soft": "#c5e8fb",
        "card_text": "#172033",
        "border_col": "#e2e8f0",
        "hero_bg": "linear-gradient(135deg, #a9dcf8 0%, #d8effd 60%, #f8bdca 100%)",
    }


# ----------------------------- RENDER SIDEBAR --------------------------------
def render_sidebar():
    """Menampilkan sidebar DanaDaily lengkap dengan navigasi ikon SVG dan tombol tema."""
    init_app_state()
    theme = get_theme_colors()

    wallet_svg = '<svg width="76" height="76" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg" style="margin: 0 auto; display: block;"><path d="M22 36L66 20C70 18.5 74 21 74 25V38H22V36Z" fill="#F8BDCA"/><path d="M18 42L72 28C76 27 80 30 80 34V45H18V42Z" fill="#A9DCF8"/><rect x="14" y="38" width="72" height="46" rx="12" fill="#2A4B8C"/><path d="M14 48C14 42.4772 18.4772 38 24 38H76C81.5228 38 86 42.4772 86 48V50H14V48Z" fill="#365BA3"/><rect x="64" y="54" width="24" height="16" rx="8" fill="#A9DCF8"/><circle cx="72" cy="62" r="4" fill="#1E293B"/></svg>'

    # Data SVG Icons dalam format URL-encoded agar bisa dirender tajam di dalam tombol
    icon_home_white = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='19' height='19' viewBox='0 0 24 24' fill='none' stroke='%23ffffff' stroke-width='2.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z'/%3E%3Cpolyline points='9 22 9 12 15 12 15 22'/%3E%3C/svg%3E"
    icon_home_dark = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='19' height='19' viewBox='0 0 24 24' fill='none' stroke='%2314233c' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z'/%3E%3Cpolyline points='9 22 9 12 15 12 15 22'/%3E%3C/svg%3E"

    icon_card_white = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='19' height='19' viewBox='0 0 24 24' fill='none' stroke='%23ffffff' stroke-width='2.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='2' y='5' width='20' height='14' rx='2'/%3E%3Cline x1='2' y1='10' x2='22' y2='10'/%3E%3C/svg%3E"
    icon_card_dark = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='19' height='19' viewBox='0 0 24 24' fill='none' stroke='%2314233c' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='2' y='5' width='20' height='14' rx='2'/%3E%3Cline x1='2' y1='10' x2='22' y2='10'/%3E%3C/svg%3E"

    icon_info_white = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='19' height='19' viewBox='0 0 24 24' fill='none' stroke='%23ffffff' stroke-width='2.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='16' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12.01' y2='8'/%3E%3C/svg%3E"
    icon_info_dark = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='19' height='19' viewBox='0 0 24 24' fill='none' stroke='%2314233c' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='16' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12.01' y2='8'/%3E%3C/svg%3E"

    # Pilih warna ikon sesuai menu mana yang sedang aktif
    img_dash = icon_home_dark if st.session_state.active_page == "Dashboard" else icon_home_white
    img_keu = icon_card_dark if st.session_state.active_page == "Keuangan" else icon_card_white
    img_tentang = icon_info_dark if st.session_state.active_page == "Tentang Kami" else icon_info_white

    # CSS Global untuk Sidebar & Tema
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800;900&display=swap');
    html, body, [class*="css"] {{ font-family: 'Nunito Sans', sans-serif; }}

    .stApp {{
        background: {theme["bg_app"]};
        color: {theme["text_main"]};
    }}

    /* Menyamakan warna bar atas bawaan Streamlit agar tidak putih saat Dark Mode */
    [data-testid="stHeader"] {{
        background: {theme["bg_app"]} !important;
    }}
    [data-testid="stToolbar"] {{
        color: {theme["text_main"]} !important;
    }}

    [data-testid="stSidebar"] {{
        background: {theme["sidebar_bg"]};
    }}
    [data-testid="stSidebar"] * {{
        color: white !important;
    }}

    /* Branding Dompet & Judul */
    .brand {{
        text-align: center;
        padding: 16px 4px 20px;
    }}
    .brand-name {{
        font-size: 27px;
        font-weight: 900;
        line-height: 1.15;
        margin-top: 8px;
        letter-spacing: -0.3px;
    }}
    .sidebar-caption {{
        text-align: center;
        opacity: 0.85;
        font-size: 12px;
        margin-top: 4px;
    }}

    /* Styling Tombol Navigasi Sidebar agar Rata Kiri & Rapi seperti Foto 2 */
    [data-testid="stSidebar"] div.stButton > button {{
        width: 100%;
        display: flex !important;
        justify-content: flex-start !important;
        align-items: center !important;
        text-align: left !important;
        padding: 13px 18px !important;
        border-radius: 14px !important;
        font-weight: 800 !important;
        font-size: 15px !important;
        border: none !important;
        margin-bottom: 4px !important;
        transition: all 0.2s ease !important;
    }}
    [data-testid="stSidebar"] div.stButton > button > div {{
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        width: 100% !important;
    }}

    /* Menu Tidak Aktif (Secondary) */
    [data-testid="stSidebar"] div.stButton > button[kind="secondary"] {{
        background: rgba(255, 255, 255, 0.14) !important;
        color: #ffffff !important;
    }}
    [data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {{
        background: rgba(255, 255, 255, 0.24) !important;
    }}

    /* Menu Aktif (Primary) */
    [data-testid="stSidebar"] div.stButton > button[kind="primary"] {{
        background: #a9dcf8 !important;
        color: #14233c !important;
        font-weight: 900 !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12) !important;
    }}
    [data-testid="stSidebar"] div.stButton > button[kind="primary"] p {{
        color: #14233c !important;
        font-weight: 900 !important;
    }}

    /* Ikon Vektor SVG di sebelah kiri masing-masing tombol menu */
    [data-testid="stSidebar"] .st-key-nav_Dashboard button p::before {{
        content: "";
        display: inline-block;
        width: 19px;
        height: 19px;
        margin-right: 12px;
        vertical-align: -4px;
        background-image: url("{img_dash}");
        background-size: contain;
        background-repeat: no-repeat;
    }}
    [data-testid="stSidebar"] .st-key-nav_Keuangan button p::before {{
        content: "";
        display: inline-block;
        width: 19px;
        height: 19px;
        margin-right: 12px;
        vertical-align: -4px;
        background-image: url("{img_keu}");
        background-size: contain;
        background-repeat: no-repeat;
    }}
    [data-testid="stSidebar"] .st-key-nav_Tentang_Kami button p::before {{
        content: "";
        display: inline-block;
        width: 19px;
        height: 19px;
        margin-right: 12px;
        vertical-align: -4px;
        background-image: url("{img_tentang}");
        background-size: contain;
        background-repeat: no-repeat;
    }}
    </style>
    """, unsafe_allow_html=True)

    with st.sidebar:
        # Logo & Nama Aplikasi
        st.markdown(
            f'<div class="brand">'
            f'{wallet_svg}'
            f'<div class="brand-name">DanaDaily</div>'
            f'<div class="sidebar-caption">Atur uang, capai tujuan</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        # Daftar Menu Navigasi (key tanpa spasi agar CSS ikon akurat)
        menus = [
            ("Dashboard", "nav_Dashboard", "Dashboard"),
            ("Keuangan", "nav_Keuangan", "Keuangan"),
            ("Tentang Kami", "nav_Tentang_Kami", "Tentang Kami"),
        ]

        for page_key, btn_key, label in menus:
            is_active = st.session_state.active_page == page_key
            if st.button(
                label,
                key=btn_key,
                type="primary" if is_active else "secondary",
                use_container_width=True,
            ):
                st.session_state.active_page = page_key
                st.rerun()

        st.markdown("---")

        # Tombol Pengaturan Mode Gelap / Terang
        theme_label = "☀️  Mode Terang" if st.session_state.dark_mode else "🌙  Mode Gelap"
        if st.button(theme_label, key="btn_theme_toggle", type="secondary", use_container_width=True):
            st.session_state.dark_mode = not st.session_state.dark_mode
            st.rerun()

        st.markdown("---")
        st.caption("Personal Finance Dashboard")
        st.caption("© 2026 DanaDaily")


# ----------------------------- MODE TES MANDIRI ------------------------------
if __name__ == "__main__":
    st.set_page_config(
        page_title="DanaDaily | Preview Sidebar",
        page_icon="💳",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    render_sidebar()
    st.title(f"Halaman Aktif: {st.session_state.active_page}")
    st.write(f"Status Mode Gelap: **{'Aktif' if st.session_state.dark_mode else 'Nonaktif'}**")
    st.info("Klik menu di sidebar sebelah kiri untuk menguji perpindahan halaman dan tombol Mode Gelap/Terang.")