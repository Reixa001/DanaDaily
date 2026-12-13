
from datetime import date

import pandas as pd
import plotly.express as px
import streamlit as st

from database import load_transactions


# ----------------------------- HELPER ----------------------------------------

def rupiah(value):
    return "Rp " + f"{float(value):,.0f}".replace(",", ".")


def period_data(df, start_date, end_date):
    if df.empty:
        return df.copy()

    return df[
        (df["transaction_date"] >= start_date)
        & (df["transaction_date"] <= end_date)
    ].copy()


def money_card(title, value, icon, color_class, note):
    st.markdown(
        f"""
        <div class="summary-card {color_class}">
            <div class="summary-icon">{icon}</div>
            <div>
                <div class="summary-label">{title}</div>
                <div class="summary-value">{rupiah(value)}</div>
                <div class="summary-note">{note}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def empty_chart_message(message):
    st.markdown(
        f'<div class="empty-chart"><span>📊</span><br>{message}</div>',
        unsafe_allow_html=True,
    )


def doughnut_chart(data, kind, colors):
    part = (
        data[data["kind"] == kind]
        .groupby("category", as_index=False)["amount"]
        .sum()
    )

    if part.empty:
        return None

    fig = px.pie(
        part,
        names="category",
        values="amount",
        hole=0.62,
        color_discrete_sequence=colors,
    )

    fig.update_traces(
        textposition="outside",
        texttemplate="%{label}<br>%{percent}",
        hovertemplate="%{label}: Rp %{value:,.0f}<extra></extra>",
    )

    fig.update_layout(
        height=260,
        margin=dict(t=8, b=8, l=8, r=8),
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Arial",
            size=10,
            color="#334155",
        ),
    )

    return fig


def ranking_card(data, kind, heading):
    part = (
        data[data["kind"] == kind]
        .groupby("category", as_index=False)["amount"]
        .sum()
        .sort_values("amount", ascending=False)
        .head(3)
    )

    total = data.loc[
        data["kind"] == kind, "amount"
    ].sum()

    rows_html = ""

    if part.empty:
        rows_html = (
            '<div class="empty-rank">'
            'Belum ada data transaksi.'
            '</div>'
        )

    else:
        for rank, row in enumerate(
            part.itertuples(index=False), start=1
        ):
            percentage = (
                row.amount / total * 100 if total else 0
            )

            rows_html += (
                '<div class="rank-row">'
                f'<span class="rank-number">{rank}.</span>'
                f'<b class="rank-name">{row.category}</b>'
                f'<span class="rank-amount">{rupiah(row.amount)}</span>'
                f'<span class="rank-percent">{percentage:.0f}%</span>'
                '</div>'
            )

    st.markdown(
        '<div class="rank-card">'
        f'<div class="rank-heading">{heading}</div>'
        f'{rows_html}'
        '</div>',
        unsafe_allow_html=True,
    )


# ----------------------------- HALAMAN DASHBOARD -----------------------------

def render_dashboard_page():

    # ----------------------------- CUSTOM CSS -----------------------------

    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Nunito Sans', sans-serif;
    }

    .stApp {
        background: #f6f8fc;
        color: #172033;
    }

    .eyebrow {
        color: #4a7be9;
        font-weight: 900;
        font-size: 12px;
        letter-spacing: 1.5px;
        text-transform: uppercase;
    }

    .page-title {
        font-size: 30px;
        font-weight: 900;
        color: #172033;
        margin: 2px 0 0;
    }

    .page-subtitle {
        color: #738096;
        margin-top: 0;
        margin-bottom: 18px;
        font-size: 14px;
    }

    .summary-card {
        display: flex;
        align-items: center;
        gap: 17px;
        padding: 20px 22px;
        min-height: 112px;
        border-radius: 22px;
        box-shadow: 0 5px 18px #23395b0b;
        margin: 4px 0 18px;
    }

    .summary-blue {
        background: #a9dcf8;
    }

    .summary-pink {
        background: #f8bdca;
    }

    .summary-soft {
        background: #c5e8fb;
    }

    .summary-icon {
        width: 54px;
        height: 54px;
        border-radius: 17px;
        display: flex;
        align-items: center;
        justify-content: center;
        background: #ffffff80;
        font-size: 29px;
        flex-shrink: 0;
    }

    .summary-label {
        font-size: 13px;
        color: #334155;
        font-weight: 700;
    }

    .summary-value {
        font-size: 22px;
        color: #101827;
        font-weight: 900;
        white-space: nowrap;
    }

    .summary-note {
        font-size: 11px;
        color: #4d6178;
        margin-top: 2px;
    }

    .panel-title {
        text-align: center;
        font-weight: 800;
        font-size: 14px;
        margin: 2px 0 5px;
        color: #24334b;
    }

    .section-rule {
        border: 0;
        border-top: 2px solid #263449;
        margin: 12px 0 8px;
    }

    .section-chip {
        text-align: center;
        margin: 0 0 12px;
    }

    .section-chip span {
        background: #a9dcf8;
        padding: 5px 13px;
        border-radius: 9px;
        font-weight: 900;
        color: #172033;
    }

    .rank-card {
        background: white;
        border-radius: 18px;
        padding: 15px 15px 17px;
        min-height: 170px;
        box-shadow: 0 5px 18px #23395b0a;
    }

    .rank-heading {
        background: #a9dcf8;
        border-radius: 9px;
        padding: 6px 9px;
        text-align: center;
        font-weight: 900;
        font-size: 13px;
        margin-bottom: 12px;
    }

    .rank-row {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 5px 0;
        font-size: 12px;
    }

    .rank-number {
        background: #f6bdca;
        border-radius: 50%;
        width: 25px;
        height: 25px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 900;
        flex-shrink: 0;
    }

    .rank-name {
        flex: 1;
        color: #263449;
    }

    .rank-amount {
        font-weight: 800;
        white-space: nowrap;
    }

    .rank-percent {
        font-weight: 800;
        min-width: 30px;
        text-align: right;
    }

    .info-card {
        background: #a9dcf8;
        border-radius: 18px;
        text-align: center;
        padding: 18px;
        min-height: 170px;
    }

    .info-icon {
        font-size: 42px;
    }

    .info-copy {
        font-size: 13px;
        font-weight: 800;
        margin: 5px 0 13px;
    }

    .empty-chart {
        height: 235px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        color: #8794a8;
        text-align: center;
        font-size: 13px;
    }

    .empty-chart span {
        font-size: 34px;
        margin-bottom: 8px;
    }

    .empty-rank {
        text-align: center;
        color: #8794a8;
        font-size: 12px;
        padding: 18px 4px;
    }

    .stButton button[kind="primary"],
    .stFormSubmitButton button[kind="primary"] {
        background: #f5b9c8;
        color: #172033;
        border: 0;
        border-radius: 12px;
        font-weight: 900;
    }

    @media(max-width:800px) {
        .page-title {
            font-size: 25px;
        }

        .summary-value {
            font-size: 19px;
        }
    }
    </style>
    """, unsafe_allow_html=True)


    # ----------------------------- JUDUL DASHBOARD -----------------------------

    st.markdown(
        '<div class="eyebrow">PERSONAL FINANCE</div>'
        '<h1 class="page-title">Dashboard Keuangan</h1>'
        '<p class="page-subtitle">'
        'Pantau kondisi keuangan dan kebiasaan transaksi Anda.'
        '</p>',
        unsafe_allow_html=True,
    )


    # ----------------------------- AMBIL DATA SUPABASE -----------------------------

    try:
        all_data = load_transactions()

    except Exception as e:
        st.error(
            "Gagal mengambil data transaksi dari database. "
            "Pastikan konfigurasi Supabase sudah benar."
        )
        st.caption(f"Detail error: {e}")
        return

    if all_data is None:
        all_data = pd.DataFrame(
            columns=[
                "id",
                "transaction_date",
                "kind",
                "category",
                "amount",
                "description",
            ]
        )

    if all_data.empty:
        all_data = pd.DataFrame(
            columns=[
                "id",
                "transaction_date",
                "kind",
                "category",
                "amount",
                "description",
            ]
        )


    # ----------------------------- FILTER PERIODE -----------------------------

    f1, f2, f3 = st.columns([1, 1, 2])

    with f1:
        start_date = st.date_input(
            "Dari tanggal",
            value=date(
                date.today().year,
                date.today().month,
                1
            ),
            key="period_start",
        )

    with f2:
        end_date = st.date_input(
            "Sampai tanggal",
            value=date.today(),
            key="period_end",
        )

    if start_date > end_date:
        st.error(
            "Tanggal awal tidak boleh melewati tanggal akhir."
        )
        return

    period = period_data(
        all_data,
        start_date,
        end_date
    )

    income = (
        period.loc[
            period["kind"] == "Pemasukan", "amount"
        ].sum()
        if not period.empty else 0
    )

    expense = (
        period.loc[
            period["kind"] == "Pengeluaran", "amount"
        ].sum()
        if not period.empty else 0
    )

    total_income = (
        all_data.loc[
            all_data["kind"] == "Pemasukan", "amount"
        ].sum()
        if not all_data.empty else 0
    )

    total_expense = (
        all_data.loc[
            all_data["kind"] == "Pengeluaran", "amount"
        ].sum()
        if not all_data.empty else 0
    )

    balance = total_income - total_expense


    # ----------------------------- KARTU RINGKASAN -----------------------------

    c1, c2, c3 = st.columns(3)

    with c1:
        money_card(
            "Saldo Anda",
            balance,
            "👛",
            "summary-blue",
            "Saldo dari seluruh transaksi",
        )

    with c2:
        money_card(
            "Pemasukan",
            income,
            "⬇️",
            "summary-soft",
            "Sesuai periode tanggal yang dipilih",
        )

    with c3:
        money_card(
            "Pengeluaran",
            expense,
            "⬆️",
            "summary-pink",
            "Sesuai periode tanggal yang dipilih",
        )


    # ----------------------------- TIGA VISUALISASI -----------------------------

    chart1, chart2, chart3 = st.columns(
        [1.08, 1, 1],
        gap="medium"
    )


    # GRAFIK PEMASUKAN DAN PENGELUARAN

    with chart1:
        with st.container(border=True):

            st.markdown(
                '<div class="panel-title">'
                'Grafik Pemasukan dan Pengeluaran'
                '</div>',
                unsafe_allow_html=True,
            )

            if period.empty:
                empty_chart_message(
                    "Tambahkan transaksi untuk melihat grafik."
                )

            else:
                monthly = period.copy()

                monthly["Bulan"] = pd.to_datetime(
                    monthly["transaction_date"]
                ).dt.strftime("%b %Y")

                monthly = monthly.groupby(
                    ["Bulan", "kind"],
                    as_index=False
                )["amount"].sum()

                months = (
                    pd.to_datetime(period["transaction_date"])
                    .dt.to_period("M")
                    .drop_duplicates()
                    .sort_values()
                    .astype(str)
                    .tolist()
                )

                month_labels = [
                    pd.Period(month).strftime("%b %Y")
                    for month in months
                ]

                fig = px.bar(
                    monthly,
                    x="Bulan",
                    y="amount",
                    color="kind",
                    barmode="group",
                    category_orders={
                        "Bulan": month_labels,
                        "kind": [
                            "Pemasukan",
                            "Pengeluaran"
                        ],
                    },
                    color_discrete_map={
                        "Pemasukan": "#a6dcf7",
                        "Pengeluaran": "#f5b7c6",
                    },
                )

                fig.update_layout(
                    height=270,
                    margin=dict(
                        t=28,
                        b=8,
                        l=8,
                        r=8
                    ),
                    legend=dict(
                        orientation="h",
                        y=-0.25,
                        x=0.5,
                        xanchor="center",
                        yanchor="top",
                    ),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(
                        family="Arial",
                        size=10,
                        color="#334155",
                    ),
                    yaxis_title="",
                    xaxis_title="",
                )

                fig.update_yaxes(
                    gridcolor="#edf1f7",
                    tickprefix="Rp ",
                    tickformat="~s",
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True,
                    config={
                        "displayModeBar": False
                    },
                )


    # GRAFIK PERSENTASE PEMASUKAN

    with chart2:
        with st.container(border=True):

            st.markdown(
                '<div class="panel-title">'
                'Persentase Pemasukan'
                '</div>',
                unsafe_allow_html=True,
            )

            fig = doughnut_chart(
                period,
                "Pemasukan",
                [
                    "#4779ed",
                    "#a98be9",
                    "#f2bd78",
                    "#f4d36d",
                    "#9bd8ed",
                    "#f3a9b9",
                ],
            )

            if fig is None:
                empty_chart_message(
                    "Belum ada data pemasukan."
                )

            else:
                st.plotly_chart(
                    fig,
                    use_container_width=True,
                    config={
                        "displayModeBar": False
                    },
                )


    # GRAFIK PERSENTASE PENGELUARAN

    with chart3:
        with st.container(border=True):

            st.markdown(
                '<div class="panel-title">'
                'Persentase Pengeluaran'
                '</div>',
                unsafe_allow_html=True,
            )

            fig = doughnut_chart(
                period,
                "Pengeluaran",
                [
                    "#4779ed",
                    "#a98be9",
                    "#f2bd78",
                    "#f4d36d",
                    "#9bd8ed",
                    "#f3a9b9",
                    "#8bc9b5",
                ],
            )

            if fig is None:
                empty_chart_message(
                    "Belum ada data pengeluaran."
                )

            else:
                st.plotly_chart(
                    fig,
                    use_container_width=True,
                    config={
                        "displayModeBar": False
                    },
                )


    # ----------------------------- ANALISIS DAN PERINGKAT -----------------------------

    st.markdown(
        '<hr class="section-rule">'
        '<div class="section-chip">'
        '<span>Analisis Pemasukan dan Pengeluaran</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    r1, r2, r3 = st.columns([1, 1, 1])

    with r1:
        ranking_card(
            period,
            "Pemasukan",
            "Peringkat Pemasukan Terbesar"
        )

    with r2:
        ranking_card(
            period,
            "Pengeluaran",
            "Peringkat Pengeluaran Terbesar"
        )

    with r3:
        st.markdown(
            '<div class="info-card">'
            '<div class="info-icon">👛</div>'
            '<div class="info-copy">'
            'Kelola keuangan dengan bijak,<br>'
            'capai tujuan lebih mudah.'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )


    # ----------------------------- FOOTER -----------------------------

    st.markdown(
        "<div style='height:22px'></div>"
        "<div style='text-align:center;color:#9aa5b5;"
        "font-size:11px'>"
        "DanaDaily · Personal Finance Dashboard"
        "</div>",
        unsafe_allow_html=True,
    )
