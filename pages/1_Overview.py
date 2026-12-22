
import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Overview | Customer Support Intelligence",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# PATH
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

.dashboard-title {
    color: #14213D;
    font-size: 34px;
    font-weight: 800;
}

.dashboard-subtitle {
    color: #64748B;
    font-size: 15px;
    margin-bottom: 25px;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(15,23,42,0.04);
}

.metric-label {
    color: #64748B;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #14213D;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

.section-title {
    color: #14213D;
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# DATABASE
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
# LOAD DATA
# --------------------------------------------------

df = get_tickets()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="dashboard-title">Customer Support Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Monitor customer tickets, sentiment, urgency and support performance.'
    '</div>',
    unsafe_allow_html=True
)

if df.empty:
    st.info(
        "No tickets available yet. Analyse and save a ticket from the main dashboard."
    )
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

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    errors="coerce"
)

# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_tickets = len(df)

high_priority = (
    df["urgency"].str.lower() == "high"
).sum()

negative_tickets = (
    df["sentiment"].str.lower() == "negative"
).sum()

positive_tickets = (
    df["sentiment"].str.lower() == "positive"
).sum()

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Key Performance Indicators</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Tickets</div>
        <div class="metric-value">{total_tickets}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">High Priority</div>
        <div class="metric-value">{high_priority}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Negative Tickets</div>
        <div class="metric-value">{negative_tickets}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Positive Tickets</div>
        <div class="metric-value">{positive_tickets}</div>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# CATEGORY ANALYSIS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Ticket Category Distribution</div>',
    unsafe_allow_html=True
)

category_counts = (
    df["category"]
    .value_counts()
    .reset_index()
)

category_counts.columns = ["Category", "Tickets"]

category_colors = {
    "Billing": "#2563EB",
    "Account": "#16A34A",
    "Technical": "#8B5CF6",
    "Delivery": "#0D9488",
    "Unknown": "#94A3B8"
}

fig_category = px.bar(
    category_counts,
    x="Category",
    y="Tickets",
    color="Category",
    text="Tickets",
    color_discrete_map=category_colors,
    title="Tickets by Category"
)

fig_category.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    showlegend=False,
    font=dict(color="#14213D"),
    xaxis_title="Category",
    yaxis_title="Number of Tickets"
)

fig_category.update_traces(
    textposition="outside"
)

st.plotly_chart(
    fig_category,
    width="stretch"
)

# --------------------------------------------------
# SENTIMENT ANALYSIS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Customer Sentiment Overview</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

sentiment_counts = (
    df["sentiment"]
    .value_counts()
    .reset_index()
)

sentiment_counts.columns = ["Sentiment", "Count"]

sentiment_colors = {
    "Positive": "#16A34A",
    "Negative": "#EF4444",
    "Neutral": "#F59E0B",
    "Unknown": "#94A3B8"
}

with col1:

    fig_sentiment = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Count",
        hole=0.55,
        color="Sentiment",
        color_discrete_map=sentiment_colors,
        title="Sentiment Distribution"
    )

    fig_sentiment.update_layout(
        paper_bgcolor="white",
        font=dict(color="#14213D")
    )

    st.plotly_chart(
        fig_sentiment,
        width="stretch"
    )

with col2:

    fig_sentiment_bar = px.bar(
        sentiment_counts,
        x="Sentiment",
        y="Count",
        color="Sentiment",
        text="Count",
        color_discrete_map=sentiment_colors,
        title="Sentiment Comparison"
    )

    fig_sentiment_bar.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        showlegend=False,
        font=dict(color="#14213D")
    )

    fig_sentiment_bar.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_sentiment_bar,
        width="stretch"
    )

# --------------------------------------------------
# URGENCY ANALYSIS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Ticket Priority Overview</div>',
    unsafe_allow_html=True
)

urgency_counts = (
    df["urgency"]
    .value_counts()
    .reset_index()
)

urgency_counts.columns = ["Urgency", "Count"]

urgency_colors = {
    "High": "#EF4444",
    "Medium": "#F59E0B",
    "Low": "#16A34A",
    "Unknown": "#94A3B8"
}

fig_urgency = px.bar(
    urgency_counts,
    x="Urgency",
    y="Count",
    color="Urgency",
    text="Count",
    color_discrete_map=urgency_colors,
    title="Ticket Urgency Distribution"
)

fig_urgency.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    showlegend=False,
    font=dict(color="#14213D")
)

fig_urgency.update_traces(
    textposition="outside"
)

st.plotly_chart(
    fig_urgency,
    width="stretch"
)

# --------------------------------------------------
# RECENT TICKETS
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Recent Customer Tickets</div>',
    unsafe_allow_html=True
)

recent_tickets = df[
    ["id", "message", "category", "sentiment", "urgency", "timestamp"]
].head(10)

st.dataframe(
    recent_tickets,
    width="stretch",
    hide_index=True
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "AI Customer Support Intelligence | Customer Analytics Dashboard"
)
