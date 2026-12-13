
import streamlit as st
import pandas as pd

from supabase import create_client


# ----------------------------- KONFIGURASI -----------------------------

TABLE_NAME = "transactions"

COLUMNS = [
    "id",
    "transaction_date",
    "kind",
    "category",
    "amount",
    "description",
]


# ----------------------------- KONEKSI SUPABASE -----------------------------

@st.cache_resource
def get_supabase_client():
    """
    Membuat koneksi Supabase.
    Kredensial dibaca dari .streamlit/secrets.toml.
    """

    try:
        supabase_url = st.secrets["supabase"]["url"]
        supabase_key = st.secrets["supabase"]["key"]

        client = create_client(
            supabase_url,
            supabase_key
        )

        return client

    except KeyError:
        raise RuntimeError(
            "Konfigurasi Supabase belum ditemukan. "
            "Periksa file .streamlit/secrets.toml."
        )


# ----------------------------- MEMBACA TRANSAKSI -----------------------------

def load_transactions():
    """
    Mengambil seluruh transaksi dari Supabase.
    Mengembalikan data dalam bentuk Pandas DataFrame.
    """

    client = get_supabase_client()

    response = (
        client.table(TABLE_NAME)
        .select("*")
        .order("transaction_date", desc=True)
        .order("id", desc=True)
        .execute()
    )

    df = pd.DataFrame(
        response.data,
        columns=COLUMNS
    )

    if df.empty:
        return df

    df["transaction_date"] = (
        pd.to_datetime(df["transaction_date"])
        .dt.date
    )

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    return df


# ----------------------------- MENAMBAHKAN TRANSAKSI -----------------------------

def insert_transaction(
    tx_date,
    kind,
    category,
    amount,
    description=""
):
    """
    Menambahkan transaksi baru ke Supabase.
    """

    client = get_supabase_client()

    if kind not in ["Pemasukan", "Pengeluaran"]:
        raise ValueError("Jenis transaksi tidak valid.")

    if float(amount) <= 0:
        raise ValueError("Nominal transaksi harus lebih dari nol.")

    data = {
        "transaction_date": tx_date.isoformat(),
        "kind": kind,
        "category": category,
        "amount": float(amount),
        "description": description.strip(),
    }

    response = (
        client.table(TABLE_NAME)
        .insert(data)
        .execute()
    )

    return response.data


# ----------------------------- MENGEDIT TRANSAKSI -----------------------------

def update_transaction(
    transaction_id,
    tx_date,
    category,
    amount,
    description=""
):
    """
    Memperbarui transaksi berdasarkan ID.
    Jenis transaksi tetap dipertahankan.
    """

    client = get_supabase_client()

    if float(amount) <= 0:
        raise ValueError("Nominal transaksi harus lebih dari nol.")

    data = {
        "transaction_date": tx_date.isoformat(),
        "category": category,
        "amount": float(amount),
        "description": description.strip(),
    }

    response = (
        client.table(TABLE_NAME)
        .update(data)
        .eq("id", int(transaction_id))
        .execute()
    )

    return response.data


# ----------------------------- MENGHAPUS TRANSAKSI -----------------------------

def delete_transaction(transaction_id):
    """
    Menghapus transaksi berdasarkan ID.
    """

    client = get_supabase_client()

    response = (
        client.table(TABLE_NAME)
        .delete()
        .eq("id", int(transaction_id))
        .execute()
    )

    return response.data
