
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
from io import BytesIO

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Export Data | Customer Support Intelligence",
    page_icon="📁",
    layout="wide"
)

# --------------------------------------------------
# PATH CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "tickets.db"

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

.page-title {
    color: #14213D;
    font-size: 34px;
    font-weight: 800;
}

.page-subtitle {
    color: #64748B;
    font-size: 15px;
    margin-bottom: 25px;
}

.section-title {
    color: #14213D;
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 12px;
}

.export-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    margin-bottom: 15px;
}

.export-heading {
    color: #14213D;
    font-size: 18px;
    font-weight: 700;
}

.export-description {
    color: #64748B;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# DATABASE FUNCTION
# --------------------------------------------------

def get_tickets():
    try:
        connection = sqlite3.connect(DB_PATH)

        df = pd.read_sql_query(
            """
            SELECT
                id,
                message,
                category,
                sentiment,
                urgency,
                response,
                timestamp,
                confidence
            FROM tickets
            ORDER BY id DESC
            """,
            connection
        )

        connection.close()
        return df

    except Exception as error:
        st.error(f"Database error: {error}")
        return pd.DataFrame()

# --------------------------------------------------
# EXCEL EXPORT FUNCTION
# --------------------------------------------------

def create_excel(data):
    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        data.to_excel(
            writer,
            index=False,
            sheet_name="Support Tickets"
        )

    output.seek(0)
    return output.getvalue()

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = get_tickets()

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.markdown(
    '<div class="page-title">Export Customer Data</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="page-subtitle">'
    'Download, preview and manage your customer support ticket data.'
    '</div>',
    unsafe_allow_html=True
)

if df.empty:
    st.info("No ticket records available. Analyse and save tickets first.")
    st.stop()

# --------------------------------------------------
# DATA CLEANING
# --------------------------------------------------

for column in ["category", "sentiment", "urgency"]:
    df[column] = df[column].fillna("Unknown")

df["confidence"] = pd.to_numeric(
    df["confidence"],
    errors="coerce"
)

# --------------------------------------------------
# DATA SUMMARY
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Dataset Summary</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", len(df))

with col2:
    st.metric("Total Columns", len(df.columns))

with col3:
    st.metric("Missing Values", int(df.isnull().sum().sum()))

# --------------------------------------------------
# DATA PREVIEW
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Data Preview</div>',
    unsafe_allow_html=True
)

st.dataframe(
    df,
    width="stretch",
    hide_index=True
)

# --------------------------------------------------
# CSV EXPORT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Download CSV File</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="export-card">
    <div class="export-heading">CSV Export</div>
    <div class="export-description">
        Download customer support records in CSV format.
        Compatible with Excel, Power BI and Python.
    </div>
</div>
""", unsafe_allow_html=True)

csv_data = df.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download CSV",
    data=csv_data,
    file_name="customer_support_tickets.csv",
    mime="text/csv",
    width="stretch"
)

# --------------------------------------------------
# EXCEL EXPORT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Download Excel File</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="export-card">
    <div class="export-heading">Excel Export</div>
    <div class="export-description">
        Download customer support records as an Excel workbook.
        Useful for reporting and further analysis.
    </div>
</div>
""", unsafe_allow_html=True)

excel_data = create_excel(df)

st.download_button(
    label="Download Excel",
    data=excel_data,
    file_name="customer_support_tickets.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    width="stretch"
)

# --------------------------------------------------
# CATEGORY-WISE EXPORT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Export by Category</div>',
    unsafe_allow_html=True
)

categories = sorted(
    df["category"].dropna().unique().tolist()
)

selected_category = st.selectbox(
    "Select Ticket Category",
    categories
)

filtered_df = df[
    df["category"] == selected_category
]

st.write(
    f"Records in {selected_category}: {len(filtered_df)}"
)

st.download_button(
    label="Download Selected Category CSV",
    data=filtered_df.to_csv(index=False).encode("utf-8-sig"),
    file_name=f"{selected_category.lower()}_tickets.csv",
    mime="text/csv",
    width="stretch"
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AI Customer Support Intelligence | Data Export Module"
)