
from datetime import date

import pandas as pd
import streamlit as st

from sidebar import get_theme_colors
from database import (
    load_transactions,
    insert_transaction,
    update_transaction,
    delete_transaction,
)


# ============================================================
# KONFIGURASI
# ============================================================

KATEGORI_PEMASUKAN = [
    "Gaji", "Uang Saku", "Hadiah", "Freelance",
    "Bisnis", "Investasi", "Lainnya"
]

KATEGORI_PENGELUARAN = [
    "Transportasi", "Makan", "Hiburan", "Tabungan",
    "Belanja", "Tagihan", "Kesehatan", "Pendidikan", "Lainnya"
]


# ============================================================
# HELPER
# ============================================================

def format_rupiah(nominal):
    return "Rp " + f"{float(nominal):,.0f}".replace(",", ".")


def hitung_ringkasan(df):
    if df.empty:
        return 0, 0, 0

    pemasukan = df.loc[
        df["kind"] == "Pemasukan", "amount"
    ].sum()

    pengeluaran = df.loc[
        df["kind"] == "Pengeluaran", "amount"
    ].sum()

    return pemasukan, pengeluaran, pemasukan - pengeluaran


# ============================================================
# CSS - MENGIKUTI SISTEM TEMA DARI sidebar.py
# ============================================================

def load_keuangan_css(theme):
    input_bg = theme["bg_card"]
    text_color = theme["text_main"]
    border_color = theme["border_col"]
    muted_color = theme["text_muted"]

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800;900&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Nunito Sans', sans-serif;
        }}

        .block-container {{
            padding-top: 2rem;
            padding-bottom: 2.5rem;
        }}

        /* ===== KONTROL FORM ===== */

        .stApp [data-baseweb="input"],
        .stApp [data-baseweb="base-input"],
        .stApp [data-baseweb="textarea"],
        .stApp [data-baseweb="select"] > div,
        .stApp [data-baseweb="datepicker"] > div {{
            background-color: {input_bg} !important;
            border-color: {border_color} !important;
        }}

        .stApp [data-baseweb="input"] input,
        .stApp [data-baseweb="base-input"] input,
        .stApp [data-baseweb="select"] input,
        .stApp [data-baseweb="select"] div,
        .stApp [data-baseweb="datepicker"] input {{
            color: {text_color} !important;
        }}

        .stApp [data-testid="stDateInput"] svg,
        .stApp [data-testid="stSelectbox"] svg,
        .stApp [data-testid="stNumberInput"] svg {{
            fill: {text_color} !important;
            color: {text_color} !important;
        }}

        .stApp [data-testid="stNumberInput"] button {{
            background-color: {input_bg} !important;
            color: {text_color} !important;
            border-color: {border_color} !important;
        }}

        /* ===== JUDUL ===== */

        .finance-eyebrow {{
            color: #4a7be9;
            font-size: 12px;
            font-weight: 900;
            letter-spacing: 1.4px;
            text-transform: uppercase;
            margin-bottom: 3px;
        }}

        .finance-title {{
            color: {text_color};
            font-size: 30px;
            line-height: 1.2;
            font-weight: 900;
            margin: 0;
        }}

        .finance-subtitle {{
            color: {muted_color};
            font-size: 14px;
            margin: 5px 0 22px 0;
        }}

        .finance-section-title {{
            color: {text_color};
            font-size: 19px;
            font-weight: 900;
            margin: 8px 0 12px 0;
        }}

        /* ===== KARTU RINGKASAN ===== */

        .finance-card {{
            background: {theme["bg_card"]};
            border: 1px solid {border_color};
            border-radius: 20px;
            padding: 18px 20px;
            min-height: 126px;
            box-shadow: 0 5px 18px rgba(35, 57, 91, 0.06);
        }}

        .finance-card.income {{
            background: {theme["card_blue"]};
        }}

        .finance-card.expense {{
            background: {theme["card_pink"]};
        }}

        .finance-card.balance {{
            background: {theme["card_soft"]};
        }}

        .finance-card-label,
        .finance-card-value {{
            color: {theme["card_text"]};
        }}

        .finance-card-label {{
            font-size: 13px;
            font-weight: 800;
            opacity: .8;
            margin-bottom: 10px;
        }}

        .finance-card-value {{
            font-size: 23px;
            font-weight: 900;
            overflow-wrap: anywhere;
        }}

        .finance-card-icon {{
            font-size: 22px;
            margin-bottom: 7px;
        }}

        /* ===== PANEL ===== */

        .finance-panel {{
            background: {input_bg};
            border: 1px solid {border_color};
            border-radius: 18px;
            padding: 18px;
        }}

        /* ===== LABEL ===== */

        .stApp [data-testid="stWidgetLabel"],
        .stApp [data-testid="stWidgetLabel"] p,
        .stApp label {{
            color: {text_color} !important;
        }}

        /* ===== INPUT TEKS ===== */

        .stApp input,
        .stApp textarea {{
            background-color: {input_bg} !important;
            color: {text_color} !important;
            border-color: {border_color} !important;
        }}

        .stApp input::placeholder,
        .stApp textarea::placeholder {{
            color: {muted_color} !important;
        }}

        /* ===== INPUT TANGGAL ===== */

        .stApp [data-testid="stDateInput"] input {{
            background-color: {input_bg} !important;
            color: {text_color} !important;
            color-scheme: light;
        }}

        .stApp [data-testid="stDateInput"] button {{
            background-color: {input_bg} !important;
            color: {text_color} !important;
        }}

        /* ===== INPUT NOMINAL ===== */

        .stApp [data-testid="stNumberInput"] input {{
            background-color: {input_bg} !important;
            color: {text_color} !important;
        }}

        .stApp [data-testid="stNumberInput"] button {{
            background-color: {input_bg} !important;
            color: {text_color} !important;
            border-color: {border_color} !important;
        }}

        /* ===== DROPDOWN ===== */

        .stApp [data-baseweb="select"] > div {{
            background-color: {input_bg} !important;
            color: {text_color} !important;
            border-color: {border_color} !important;
        }}

        .stApp [data-baseweb="select"] span {{
            color: {text_color} !important;
        }}

        .stApp [data-baseweb="select"] svg {{
            fill: {text_color} !important;
        }}

        /* ===== RADIO BUTTON ===== */

        .stApp [data-testid="stRadio"] input {{
            accent-color: #c94155 !important;
        }}

        .stApp [data-testid="stRadio"] label,
        .stApp [data-testid="stRadio"] p {{
            color: {text_color} !important;
        }}

        /* ===== EXPANDER ===== */

        .stApp [data-testid="stExpander"] details summary {{
            background-color: {input_bg} !important;
            color: {text_color} !important;
        }}

        .stApp [data-testid="stExpander"] details summary p {{
            color: {text_color} !important;
        }}

        /* ===== TOMBOL ===== */

        div.stButton > button,
        div.stFormSubmitButton > button {{
            border-radius: 11px;
            font-weight: 800;
            min-height: 40px;
        }}

        div.stFormSubmitButton > button[kind="primary"],
        div.stButton > button[kind="primary"] {{
            background: #c94155;
            color: #ffffff;
            border: 0;
        }}

        /* ===== TABEL ===== */

        div[data-testid="stDataFrame"] {{
            border: 1px solid {border_color};
            border-radius: 13px;
            overflow: hidden;
        }}

        /* ===== RESPONSIVE ===== */

        @media (max-width: 800px) {{
            .finance-title {{ font-size: 25px; }}
            .finance-card-value {{ font-size: 19px; }}
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# KARTU RINGKASAN
# ============================================================

def tampilkan_ringkasan(df):
    pemasukan, pengeluaran, saldo = hitung_ringkasan(df)

    st.markdown(
        '<div class="finance-section-title">Ringkasan Keuangan</div>',
        unsafe_allow_html=True,
    )

    cards = [
        ("Total Pemasukan", pemasukan, "↗", "income"),
        ("Total Pengeluaran", pengeluaran, "↘", "expense"),
        ("Saldo Bersih", saldo, "◈", "balance"),
    ]

    columns = st.columns(3)

    for col, (label, value, icon, color) in zip(columns, cards):
        with col:
            st.markdown(
                f"""
                <div class="finance-card {color}">
                    <div class="finance-card-icon">{icon}</div>
                    <div class="finance-card-label">{label}</div>
                    <div class="finance-card-value">{format_rupiah(value)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ============================================================
# FORM TAMBAH TRANSAKSI
# ============================================================

def form_transaksi():
    st.markdown(
        '<div class="finance-section-title">Tambah Transaksi</div>',
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        jenis = st.radio(
            "Jenis Transaksi",
            ["Pemasukan", "Pengeluaran"],
            horizontal=True,
            key="keuangan_jenis_tambah",
        )

        kategori_list = (
            KATEGORI_PEMASUKAN
            if jenis == "Pemasukan"
            else KATEGORI_PENGELUARAN
        )

        with st.form("form_tambah_transaksi", clear_on_submit=True):
            col1, col2 = st.columns(2)

            with col1:
                tanggal = st.date_input(
                    "Tanggal Transaksi",
                    value=date.today(),
                    key="keuangan_tanggal_tambah",
                )

                kategori = st.selectbox(
                    "Kategori",
                    kategori_list,
                    key="keuangan_kategori_tambah",
                )

            with col2:
                keterangan = st.text_input(
                    "Keterangan",
                    placeholder="Contoh: Gaji bulanan",
                    key="keuangan_keterangan_tambah",
                )

                nominal = st.number_input(
                    "Nominal (Rp)",
                    min_value=1,
                    value=10000,
                    step=1000,
                    format="%d",
                    key="keuangan_nominal_tambah",
                )

            submitted = st.form_submit_button(
                "＋ Simpan Transaksi",
                use_container_width=True,
                type="primary",
            )

            if submitted:
                if not keterangan.strip():
                    st.error("Keterangan transaksi harus diisi.")

                elif nominal <= 0:
                    st.error("Nominal harus lebih dari 0.")

                else:
                    try:
                        insert_transaction(
                            tanggal,
                            jenis,
                            kategori,
                            nominal,
                            keterangan,
                        )

                        st.success("Transaksi berhasil disimpan.")
                        st.rerun()

                    except Exception as e:
                        st.error(f"Gagal menyimpan transaksi: {e}")


# ============================================================
# FILTER TRANSAKSI
# ============================================================

def filter_transaksi(df):
    col1, col2, col3 = st.columns([1, 1, 1.5])

    with col1:
        filter_jenis = st.selectbox(
            "Jenis",
            ["Semua", "Pemasukan", "Pengeluaran"],
            key="filter_jenis_keuangan",
        )

    with col2:
        kategori_options = ["Semua"] + sorted(
            df["category"].dropna().unique().tolist()
        )

        filter_kategori = st.selectbox(
            "Kategori",
            kategori_options,
            key="filter_kategori_keuangan",
        )

    with col3:
        pencarian = st.text_input(
            "Cari Transaksi",
            placeholder="Cari keterangan...",
            key="cari_keuangan",
        )

    hasil = df.copy()

    if filter_jenis != "Semua":
        hasil = hasil[hasil["kind"] == filter_jenis]

    if filter_kategori != "Semua":
        hasil = hasil[hasil["category"] == filter_kategori]

    if pencarian.strip():
        hasil = hasil[
            hasil["description"].str.contains(
                pencarian.strip(),
                case=False,
                na=False,
            )
        ]

    return hasil


# ============================================================
# RIWAYAT TRANSAKSI
# ============================================================

def tampilkan_riwayat(df, theme):
    st.markdown(
        '<div class="finance-section-title">Riwayat Transaksi</div>',
        unsafe_allow_html=True,
    )

    if df.empty:
        st.info(
            "Belum ada transaksi. Silakan tambahkan transaksi "
            "untuk melihat riwayat keuangan."
        )
        return

    hasil = filter_transaksi(df)

    st.caption(f"Menampilkan {len(hasil)} transaksi")

    if hasil.empty:
        st.warning("Transaksi yang dicari tidak ditemukan.")
        return

    tampilan = hasil.sort_values(
        by=["transaction_date", "id"],
        ascending=[False, False],
    ).copy()

    tampilan["transaction_date"] = tampilan[
        "transaction_date"
    ].apply(lambda value: value.strftime("%d-%m-%Y"))

    tampilan["amount"] = tampilan.apply(
        lambda row: (
            ("+ " if row["kind"] == "Pemasukan" else "- ")
            + format_rupiah(row["amount"])
        ),
        axis=1,
    )

    tampilan = tampilan.rename(
        columns={
            "transaction_date": "Tanggal",
            "description": "Keterangan",
            "category": "Kategori",
            "kind": "Jenis",
            "amount": "Nominal",
        }
    )

    tabel_style = (
        tampilan[
            ["Tanggal", "Keterangan", "Kategori", "Jenis", "Nominal"]
        ]
        .style
        .set_properties(
            **{
                "background-color": theme["bg_card"],
                "color": theme["text_main"],
                "border-color": theme["border_col"],
            }
        )
        .set_table_styles([
            {
                "selector": "th",
                "props": [
                    ("background-color", theme["card_soft"]),
                    ("color", theme["text_main"]),
                    ("border-color", theme["border_col"]),
                ],
            }
        ])
    )

    st.dataframe(
        tabel_style,
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# EDIT TRANSAKSI
# ============================================================

def edit_transaksi(df):
    st.markdown(
        '<div class="finance-section-title">Edit Transaksi</div>',
        unsafe_allow_html=True,
    )

    if df.empty:
        st.info("Belum ada transaksi untuk diedit.")
        return

    data = df.sort_values(
        by=["transaction_date", "id"],
        ascending=[False, False],
    )

    pilihan = {
        (
            f'{row.transaction_date.strftime("%d-%m-%Y")} | '
            f'{row.description or "(Tanpa keterangan)"} | '
            f'{format_rupiah(row.amount)}'
        ): int(row.id)
        for row in data.itertuples(index=False)
    }

    with st.container(border=True):
        label = st.selectbox(
            "Pilih transaksi yang akan diedit",
            list(pilihan.keys()),
            key="pilih_edit_keuangan",
        )

        transaction_id = pilihan[label]

        transaksi = df.loc[
            df["id"] == transaction_id
        ].iloc[0]

        jenis = transaksi["kind"]

        kategori_list = (
            KATEGORI_PEMASUKAN
            if jenis == "Pemasukan"
            else KATEGORI_PENGELUARAN
        )

        kategori_lama = transaksi["category"]

        kategori_index = (
            kategori_list.index(kategori_lama)
            if kategori_lama in kategori_list
            else 0
        )

        with st.form("form_edit_transaksi"):
            col1, col2 = st.columns(2)

            with col1:
                tanggal = st.date_input(
                    "Tanggal",
                    value=transaksi["transaction_date"],
                    key="edit_tanggal_keuangan",
                )

                kategori = st.selectbox(
                    "Kategori",
                    kategori_list,
                    index=kategori_index,
                    key="edit_kategori_keuangan",
                )

            with col2:
                keterangan = st.text_input(
                    "Keterangan",
                    value=str(transaksi["description"] or ""),
                    key="edit_keterangan_keuangan",
                )

                nominal = st.number_input(
                    "Nominal (Rp)",
                    min_value=1,
                    value=max(1, int(transaksi["amount"])),
                    step=1000,
                    format="%d",
                    key="edit_nominal_keuangan",
                )

            simpan = st.form_submit_button(
                "Simpan Perubahan",
                type="primary",
                use_container_width=True,
            )

            if simpan:
                if not keterangan.strip():
                    st.error("Keterangan tidak boleh kosong.")

                else:
                    try:
                        update_transaction(
                            transaction_id,
                            tanggal,
                            kategori,
                            nominal,
                            keterangan,
                        )

                        st.success("Transaksi berhasil diperbarui.")
                        st.rerun()

                    except Exception as e:
                        st.error(f"Gagal memperbarui transaksi: {e}")


# ============================================================
# HAPUS TRANSAKSI
# ============================================================

def hapus_transaksi(df):
    st.markdown(
        '<div class="finance-section-title">Hapus Transaksi</div>',
        unsafe_allow_html=True,
    )

    if df.empty:
        st.info("Belum ada transaksi untuk dihapus.")
        return

    data = df.sort_values(
        by=["transaction_date", "id"],
        ascending=[False, False],
    )

    pilihan = {
        (
            f'{row.transaction_date.strftime("%d-%m-%Y")} | '
            f'{row.description or "(Tanpa keterangan)"} | '
            f'{format_rupiah(row.amount)}'
        ): int(row.id)
        for row in data.itertuples(index=False)
    }

    with st.container(border=True):
        label = st.selectbox(
            "Pilih transaksi yang akan dihapus",
            list(pilihan.keys()),
            key="pilih_hapus_keuangan",
        )

        transaction_id = pilihan[label]

        konfirmasi = st.checkbox(
            "Saya yakin ingin menghapus transaksi ini.",
            key="konfirmasi_hapus_keuangan",
        )

        if st.button(
            "Hapus Transaksi",
            type="primary",
            use_container_width=True,
            key="tombol_hapus_keuangan",
            disabled=not konfirmasi,
        ):
            try:
                delete_transaction(transaction_id)

                st.success("Transaksi berhasil dihapus.")
                st.rerun()

            except Exception as e:
                st.error(f"Gagal menghapus transaksi: {e}")


# ============================================================
# HALAMAN UTAMA
# ============================================================

def show_keuangan():
    # Tema diambil dari sidebar.py.
    # Navigasi utama dikelola oleh app.py.
    theme = get_theme_colors()

    load_keuangan_css(theme)

    st.markdown(
        """
        <div class="finance-eyebrow">PERSONAL FINANCE</div>
        <h1 class="finance-title">Keuangan</h1>
        <p class="finance-subtitle">
            Kelola dan pantau seluruh pemasukan serta pengeluaran
            keuanganmu dengan mudah.
        </p>
        """,
        unsafe_allow_html=True,
    )

    # Memuat transaksi dari Supabase
    try:
        df = load_transactions()

    except Exception as e:
        st.error(f"Gagal mengambil data dari Supabase: {e}")
        return

    tampilkan_ringkasan(df)

    st.divider()

    form_transaksi()

    st.divider()

    # Memuat ulang data setelah bagian tambah transaksi
    try:
        df = load_transactions()
        tampilkan_riwayat(df, theme)

    except Exception as e:
        st.error(f"Gagal memuat riwayat transaksi: {e}")

    st.divider()

    with st.expander("⚙️ Pengelolaan Transaksi"):
        tab_edit, tab_hapus = st.tabs(
            ["Edit Transaksi", "Hapus Transaksi"]
        )

        with tab_edit:
            try:
                edit_transaksi(load_transactions())
            except Exception as e:
                st.error(f"Gagal memuat transaksi untuk diedit: {e}")

        with tab_hapus:
            try:
                hapus_transaksi(load_transactions())
            except Exception as e:
                st.error(f"Gagal memuat transaksi untuk dihapus: {e}")


# ============================================================
# MODE PENGUJIAN MANDIRI
# ============================================================

if __name__ == "__main__":
    st.set_page_config(
        page_title="DanaDaily | Keuangan",
        page_icon="💳",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    from sidebar import init_app_state, render_sidebar

    init_app_state()
    render_sidebar()

    show_keuangan()
