import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
import pandas as pd


st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
require_login()

# Styling
st.markdown("""
<style>
    .stApp {
        color: white;
    }

    h1, h2, h3, h4, p, label {
        color: white !important;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"] {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("Main Dashboard")
st.caption("Choose a section using the tabs below.")

nba_tab, cyber_tab, it_tab = st.tabs([
    "📊Data Science",
    "🔐 Cyber security",
    "💻 IT"
])

with nba_tab:
    # Load NBA data directly from CSV
    df = pd.read_csv("DATA/nba_top_70_player_no_gp.csv")

    st.title("NBA Database")
    st.caption("A quick overview of player performance and team statistics.")

    # Filters
    st.sidebar.header("Dashboard filters")

    if "team" in df.columns:
        teams = sorted(df["team"].dropna().unique())
        selected_teams = st.sidebar.multiselect(
            "Select teams", teams, default=teams
        )
        df = df[df["team"].isin(selected_teams)]

    # Select numeric columns
    numbers = df.select_dtypes(include="number").columns.tolist()

    if not numbers:
        st.error("There are no numeric columns to display.")
        st.stop()

    default = numbers.index("pts") if "pts" in numbers else 0

    measure = st.sidebar.selectbox(
        "Performance measure", numbers, index=default
    )

    if df.empty:
        st.warning("No players match your filters.")
        st.stop()

    # Performance overview
    st.subheader("Performance overview")

    a, b, c = st.columns(3)

    a.metric("Players shown", len(df))
    b.metric(f"Average {measure.upper()}", f"{df[measure].mean():.1f}")
    c.metric(f"Highest {measure.upper()}", f"{df[measure].max():.1f}")

    # Charts
    left, right = st.columns(2)

    with left:
        st.subheader(f"Top 10 players by {measure.upper()}")

        if "name" in df.columns:
            top = df[["name", measure]].dropna()
            top = top.sort_values(measure, ascending=False).head(10)

            st.bar_chart(top.set_index("name"))

    with right:
        st.subheader(f"Average {measure.upper()} by team")

        if "team" in df.columns:
            team_avg = df.groupby("team")[measure].mean()
            st.bar_chart(team_avg.sort_values(ascending=False))

with cyber_tab:
    st.title("Cyber security")
    st.write("Welcome to the Cyber security section.")
    st.info("Cyber security content and statistics can be added here.")
    df = pd.read_csv("DATA/cybersecurity.csv")

    st.subheader("Security Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Attacks", len(df))
    col2.metric("High/Critical Attacks",
                len(df[df["severity"].isin(["High", "Critical"])]))
    col3.metric("Blocked Attacks",
                len(df[df["status"] == "Blocked"]))

    st.subheader("Filter Data")

    attack_filter = st.multiselect(
        "Select Attack Type",
        df["attack_type"].unique(),
        default=df["attack_type"].unique()
    )

    filtered_df = df[df["attack_type"].isin(attack_filter)]

    st.subheader("Cyber Security Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Attacks by Type")
        st.bar_chart(filtered_df["attack_type"].value_counts())

    with col2:
        st.write("Attacks by Severity")
        st.bar_chart(filtered_df["severity"].value_counts())
    

with it_tab:
    st.title("IT")
    st.write("Welcome to the IT section.")
    st.info("IT content and statistics can be added here.")
    df = pd.read_csv("DATA/it_support.csv")

    st.subheader("IT Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Devices", df["device_id"].nunique())
    col2.metric("Online Devices",
                len(df[df["status"] == "Online"]))
    col3.metric("Total IT Issues",
                len(df[df["issue_type"] != "None"]))

    st.subheader("Filter Data")

    department_filter = st.multiselect(
        "Select Department",
        df["department"].unique(),
        default=df["department"].unique()
    )

    filtered_df = df[df["department"].isin(department_filter)]

    st.subheader("IT Performance Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Devices by Type")
        st.bar_chart(filtered_df["device_type"].value_counts())

    with col2:
        st.write("IT Issues by Type")
        issues = filtered_df[filtered_df["issue_type"] != "None"]
        st.bar_chart(issues["issue_type"].value_counts())

    st.subheader("Resource Usage")

    st.bar_chart(
        filtered_df.set_index("device_id")[
            ["cpu_usage_percent", "ram_usage_percent",
             "storage_usage_percent"]
        ].head(15)
    )