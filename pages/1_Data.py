
import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Database Management")
st.write("View your NBA, Cyber Security and IT datasets.")

# ---------------- NBA DATA ----------------

st.header("🏀 NBA Data")

conn = connect_database()

try:
    df = get_all_records(conn)

    if df.empty:
        st.info("The NBA database has no data yet. Run `python load_data.py` first.")
    else:
        # Search
        left, right = st.columns([1, 2])

        search_column = left.selectbox(
            "Search in column",
            get_columns(conn)
        )

        search_text = right.text_input("Contains")

        if search_text:
            df = search_records(conn, search_column, search_text)

        # Sort
        sort_column = st.selectbox("Sort by", df.columns)
        largest_first = st.checkbox("Largest first", value=True)

        df = df.sort_values(
            sort_column,
            ascending=not largest_first
        )

        st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
        st.dataframe(df, hide_index=True, use_container_width=True)

finally:
    conn.close()


# ---------------- CYBER SECURITY DATA ----------------

st.divider()
st.header("🔐 Cyber Security Data")

try:
    cyber_df = pd.read_csv("DATA/cybersecurity.csv")

    st.caption(f"Total records: {len(cyber_df)}")
    st.dataframe(cyber_df, hide_index=True, use_container_width=True)

except FileNotFoundError:
    st.warning("Cyber Security dataset not found in the DATA folder.")


# ---------------- IT SUPPORT DATA ----------------

st.divider()
st.header("💻 IT Support Data")

try:
    it_df = pd.read_csv("DATA/it_support.csv")

    st.caption(f"Total records: {len(it_df)}")
    st.dataframe(it_df, hide_index=True, use_container_width=True)

except FileNotFoundError:
    st.warning("IT Support dataset not found in the DATA folder.")
