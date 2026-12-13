import streamlit as st
from sidebar import get_theme_colors, render_sidebar


def render_tentang_page():
    """Menampilkan konten halaman Tentang Kami (mengambil tema dari sidebar.py)."""
    theme = get_theme_colors()

    hero_wallet_svg = '<svg width="115" height="115" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="rgba(255,255,255,0.45)"/><path d="M24 37L65 22C69 20.5 73 23 73 27V39H24V37Z" fill="#F48FB1"/><path d="M20 43L71 30C75 29 79 32 79 36V46H20V43Z" fill="#4779ED"/><rect x="16" y="39" width="68" height="43" rx="11" fill="#1E3A8A"/><path d="M16 48C16 43 20 39 25 39H75C80 39 84 43 84 48V50H16V48Z" fill="#2B50AA"/><rect x="63" y="54" width="23" height="15" rx="7.5" fill="#A9DCF8"/><circle cx="71" cy="61.5" r="3.5" fill="#172033"/></svg>'

    # ----------------------------- CUSTOM CSS KONTEN -------------------------
    st.markdown(f"""
    <style>
    /* Header Halaman */
    .eyebrow {{ color:#4a7be9; font-weight:900; font-size:12px; letter-spacing:1.5px; text-transform:uppercase; }}
    .page-title {{ font-size:30px; font-weight:900; color:{theme["text_main"]}; margin:2px 0 0; }}
    .page-subtitle {{ color:{theme["text_muted"]}; margin-top:0; margin-bottom:20px; font-size:14px; }}

    /* Hero Banner */
    .hero-banner {{
        background: {theme["hero_bg"]};
        border-radius: 24px;
        padding: 28px 34px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 24px;
        margin-bottom: 22px;
        box-shadow: 0 8px 24px #23395b12;
    }}
    .hero-badge {{
        display: inline-block;
        background: rgba(255, 255, 255, 0.75);
        color: #1e3a8a;
        font-size: 11.5px;
        font-weight: 900;
        padding: 5px 12px;
        border-radius: 20px;
        margin-bottom: 10px;
    }}
    .hero-title {{
        font-size: 23px;
        font-weight: 900;
        color: {theme["card_text"]};
        margin: 0 0 8px;
        line-height: 1.3;
    }}
    .hero-desc {{
        font-size: 14px;
        color: {theme["card_text"]};
        opacity: 0.9;
        line-height: 1.65;
        margin: 0;
        max-width: 680px;
    }}

    /* Section Heading Chip */
    .section-rule {{ border:0; border-top:2px solid {theme["border_col"]}; margin: 22px 0 10px; }}
    .section-chip {{ text-align:center; margin: -22px 0 18px; }}
    .section-chip span {{
        background: #a9dcf8;
        padding: 5px 16px;
        border-radius: 10px;
        font-weight: 900;
        font-size: 13px;
        color: #172033;
    }}

    /* Mini Card Tujuan & Manfaat */
    .mini-card {{
        border-radius: 20px;
        padding: 22px 24px;
        min-height: 155px;
        box-shadow: 0 5px 18px #23395b0b;
        margin-bottom: 10px;
    }}
    .mini-blue {{ background: {theme["card_blue"]}; color: {theme["card_text"]}; }}
    .mini-pink {{ background: {theme["card_pink"]}; color: {theme["card_text"]}; }}
    .mini-card h4 {{ font-weight: 900; font-size: 16.5px; margin-bottom: 8px; }}
    .mini-card p {{ font-size: 13.5px; line-height: 1.6; margin: 0; }}

    /* Feature Cards (4 Kolom) */
    .feature-card {{
        background: {theme["bg_card"]};
        border: 1px solid {theme["border_col"]};
        border-radius: 18px;
        padding: 20px 18px;
        min-height: 175px;
        box-shadow: 0 5px 16px #23395b08;
    }}
    .feature-icon {{
        width: 44px;
        height: 44px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        margin-bottom: 12px;
    }}
    .fi-blue {{ background: #a9dcf8; color: #14233c; }}
    .fi-pink {{ background: #f8bdca; color: #14233c; }}
    .feature-title {{ font-weight: 900; font-size: 14.5px; color: {theme["text_main"]}; margin-bottom: 6px; }}
    .feature-text {{ font-size: 12.5px; color: {theme["text_muted"]}; line-height: 1.55; margin: 0; }}

    /* Kartu Tim Pengembang (2x2 Grid) */
    .member-card {{
        background: {theme["bg_card"]};
        border: 1px solid {theme["border_col"]};
        border-radius: 18px;
        padding: 20px 22px;
        display: flex;
        align-items: center;
        gap: 16px;
        margin-bottom: 14px;
        box-shadow: 0 5px 16px #23395b08;
    }}
    .avatar {{
        width: 50px;
        height: 50px;
        background: #a9dcf8;
        color: #14233c;
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 18px;
        font-weight: 900;
        flex-shrink: 0;
    }}
    .avatar.pink {{ background: #f8bdca; }}
    .member-name {{ font-size: 15.5px; font-weight: 800; color: {theme["text_main"]}; margin: 0; }}
    .member-tag {{ font-size: 12px; color: {theme["text_muted"]}; margin-top: 2px; }}

    @media(max-width: 768px) {{
        .hero-banner {{ flex-direction: column-reverse; text-align: center; padding: 22px; }}
    }}
    </style>
    """, unsafe_allow_html=True)

    # ----------------------------- KONTEN TENTANG APLIKASI -------------------
    st.markdown(
        '<div class="eyebrow">INFORMASI APLIKASI</div>'
        '<h1 class="page-title">Tentang DanaDaily</h1>'
        '<p class="page-subtitle">Solusi pencatatan dan visualisasi keuangan harian yang praktis, ringan, dan terstruktur.</p>',
        unsafe_allow_html=True,
    )

    # 1. HERO BANNER DESKRIPSI APLIKASI
    st.markdown(f"""
    <div class="hero-banner">
    <div>
    <span class="hero-badge">PERSONAL FINANCE WEB APP</span>
    <h2 class="hero-title">Kelola Arus Kas Harian Lebih Terarah & Transparan</h2>
    <p class="hero-desc"><b>DanaDaily</b> adalah aplikasi pengelolaan keuangan pribadi berbasis web yang membantu individu mencatat setiap pemasukan dan pengeluaran secara rinci, memantau sisa saldo secara otomatis, serta mengevaluasi kebiasaan belanja melalui grafik visual yang mudah dipahami.</p>
    </div>
    <div style="flex-shrink: 0;">{hero_wallet_svg}</div>
    </div>
    """, unsafe_allow_html=True)

    # 2. TUJUAN & NILAI UTAMA (2 KOLOM PASTEL)
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        st.markdown("""
        <div class="mini-card mini-blue">
            <h4>🎯 Tujuan Aplikasi</h4>
            <p>
                Membantu pengguna membangun kedisiplinan finansial dengan menyediakan sarana pencatatan transaksi harian yang rapi, mengontrol pos pengeluaran terbesar, serta mendukung perencanaan target keuangan jangka pendek maupun jangka panjang.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="mini-card mini-pink">
            <h4>💡 Manfaat Bagi Pengguna</h4>
            <p>
                Pengguna tidak lagi kesulitan melacak ke mana perginya uang setiap bulan. Seluruh data dirangkum otomatis menjadi informasi persentase kategori dan peringkat transaksi sehingga keputusan finansial lebih bijak.
            </p>
        </div>
        """, unsafe_allow_html=True)

    # 3. FITUR UNGGULAN (4 KOLOM)
    st.markdown(
        '<hr class="section-rule">'
        '<div class="section-chip"><span>Fitur Utama DanaDaily</span></div>',
        unsafe_allow_html=True,
    )

    f1, f2, f3, f4 = st.columns(4, gap="medium")
    with f1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon fi-blue">📝</div>
            <div class="feature-title">Catat & Kelola Transaksi</div>
            <p class="feature-text">Tambah, ubah, dan hapus catatan pemasukan maupun pengeluaran lengkap dengan tanggal, kategori, dan keterangan.</p>
        </div>
        """, unsafe_allow_html=True)

    with f2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon fi-pink">📊</div>
            <div class="feature-title">Grafik Arus Keuangan</div>
            <p class="feature-text">Visualisasi perbandingan pemasukan dan pengeluaran bulanan dalam diagram batang serta diagram donat per kategori.</p>
        </div>
        """, unsafe_allow_html=True)

    with f3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon fi-blue">🏆</div>
            <div class="feature-title">Analisis & Peringkat</div>
            <p class="feature-text">Menampilkan 3 kategori pemasukan dan pengeluaran terbesar beserta nominal dan persentasenya secara otomatis.</p>
        </div>
        """, unsafe_allow_html=True)

    with f4:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon fi-pink">📅</div>
            <div class="feature-title">Filter Periode Fleksibel</div>
            <p class="feature-text">Pantau kondisi saldo dan riwayat transaksi berdasarkan rentang tanggal, bulan, maupun tahun yang dipilih.</p>
        </div>
        """, unsafe_allow_html=True)

    # 4. TIM PENGEMBANG (4 ANGGOTA - GRID 2x2)
    st.markdown(
        '<hr class="section-rule">'
        '<div class="section-chip"><span>Tim Pengembang</span></div>',
        unsafe_allow_html=True,
    )

    row1_col1, row1_col2 = st.columns(2, gap="medium")
    with row1_col1:
        st.markdown("""
        <div class="member-card">
            <div class="avatar">HA</div>
            <div>
                <div class="member-name">Hasan Adit Mualim</div>
                <div class="member-tag">Developer DanaDaily</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with row1_col2:
        st.markdown("""
        <div class="member-card">
            <div class="avatar pink">EA</div>
            <div>
                <div class="member-name">Elvina Alya Muzhaffar</div>
                <div class="member-tag">Developer DanaDaily</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    row2_col1, row2_col2 = st.columns(2, gap="medium")
    with row2_col1:
        st.markdown("""
        <div class="member-card">
            <div class="avatar pink">ZN</div>
            <div>
                <div class="member-name">Zahra Naviatur Rohmah</div>
                <div class="member-tag">Developer DanaDaily</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with row2_col2:
        st.markdown("""
        <div class="member-card">
            <div class="avatar">NS</div>
            <div>
                <div class="member-name">Nazala Shayla Maulidia</div>
                <div class="member-tag">Developer DanaDaily</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        "<div style='height:28px'></div>"
        "<div style='text-align:center;color:#9aa5b5;font-size:11px'>DanaDaily · Personal Finance Dashboard</div>",
        unsafe_allow_html=True,
    )


# ----------------------------- MODE TES MANDIRI ------------------------------
# Bagian ini otomatis tidak dijalankan saat file dipanggil dari app.py
if __name__ == "__main__":
    st.set_page_config(
        page_title="DanaDaily | Tentang Aplikasi",
        page_icon="💳",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    render_sidebar()
    render_tentang_page()