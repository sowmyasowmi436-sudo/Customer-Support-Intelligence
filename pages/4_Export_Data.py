
import streamlit as st
import pandas as pd
import sqlite3
import io
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "tickets.db"

st.set_page_config(
    page_title="Export Data | AI Support",
    page_icon="ðŸ“¥",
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


st.title("ðŸ“¥ Export Customer Support Data")
st.caption("Download and manage your analyzed customer support records.")

st.divider()

df = get_tickets()

if df.empty:
    st.info("No ticket records available for export.")
    st.stop()

st.metric("Available Records", len(df))

st.subheader("ðŸ“¦ Export Options")

export_format = st.selectbox(
    "Select export format",
    ["CSV", "Excel"]
)

if export_format == "CSV":
    file_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="ðŸ“¥ Download CSV",
        data=file_data,
        file_name="customer_support_data.csv",
        mime="text/csv",
        use_container_width=True
    )

elif export_format == "Excel":
    output = io.BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            index=False,
            sheet_name="Tickets"
        )

    st.download_button(
        label="ðŸ“¥ Download Excel",
        data=output.getvalue(),
        file_name="customer_support_data.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        width="stretch"
    )

st.divider()

st.subheader("ðŸ“‹ Export Preview")
st.dataframe(
    df,
    width="stretch",
    hide_index=True
)

st.caption("AI Customer Support Intelligence | Data Export Module")



