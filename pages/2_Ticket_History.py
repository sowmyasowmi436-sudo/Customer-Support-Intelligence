
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "tickets.db"

st.set_page_config(
    page_title="Ticket History | AI Support",
    page_icon="📂",
    layout="wide"
)

# AI Tech Theme
st.markdown("""
<style>
.stApp {background-color: #F8FAFC;}
h1, h2, h3 {color: #172554 !important;}
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 18px;
}
[data-testid="stMetricValue"] {
    color: #2563EB !important;
    font-weight: 700;
}
[data-testid="stSidebar"] {
    background-color: #EFF6FF;
}
.stDownloadButton > button {
    background-color: #16A34A;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


def get_tickets():
    with sqlite3.connect(DB_PATH) as connection:
        return pd.read_sql_query(
            "SELECT * FROM tickets ORDER BY id DESC",
            connection
        )


st.title("📂 Customer Ticket History")
st.caption("Search, filter and explore analyzed customer support tickets.")

st.divider()

df = get_tickets()

if df.empty:
    st.info("No tickets available. Analyze some tickets first.")
    st.stop()

# Search
st.subheader("🔍 Search Tickets")

search = st.text_input(
    "Search customer messages",
    placeholder="Enter a keyword..."
)

if search:
    df = df[
        df["message"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# Category filter
categories = ["All"] + sorted(
    df["category"].dropna().unique().tolist()
)

selected_category = st.selectbox(
    "Filter by category",
    categories
)

if selected_category != "All":
    df = df[df["category"] == selected_category]

# Results
st.divider()

st.metric("Tickets Found", len(df))

if df.empty:
    st.warning("No matching tickets found.")
else:
    st.dataframe(
        df,
        width="stretch",
        hide_index=True
    )

    # CSV export
    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Filtered Tickets",
        data=csv_data,
        file_name="ticket_history.csv",
        mime="text/csv",
        width="stretch"
    )
