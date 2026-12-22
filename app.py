
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
import sqlite3

from pathlib import Path
from datetime import datetime
from src.sentiment_analyzer import analyze_sentiment


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "ticket_classifier.pkl"
DB_PATH = BASE_DIR / "database" / "tickets.db"

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Customer Support Intelligence",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 3. PROFESSIONAL AI TECH THEME
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F8FAFC;
}

h1, h2, h3 {
    color: #172554 !important;
    font-weight: 700 !important;
}

p {
    color: #475569;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 18px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #2563EB !important;
    font-weight: 700;
}

.stButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 10px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}

.stDownloadButton > button {
    background-color: #16A34A;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}

[data-testid="stSidebar"] {
    background-color: #EFF6FF;
}

.stTextInput input,
.stTextArea textarea {
    border-radius: 8px;
    border: 1px solid #CBD5E1;
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

hr {
    border-color: #E2E8F0;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. DATABASE SETUP AND MIGRATION
# ==========================================

def create_table():

    with sqlite3.connect(DB_PATH) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message TEXT NOT NULL,
                category TEXT,
                sentiment TEXT,
                urgency TEXT,
                response TEXT,
                timestamp TEXT,
                confidence REAL
            )
        """)

        # Read existing database columns
        columns = [
            row[1]
            for row in connection.execute(
                "PRAGMA table_info(tickets)"
            ).fetchall()
        ]

        # Add missing columns without deleting old records
        required_columns = {
            "message": "TEXT",
            "category": "TEXT",
            "sentiment": "TEXT",
            "urgency": "TEXT",
            "response": "TEXT",
            "timestamp": "TEXT",
            "confidence": "REAL"
        }

        for column, data_type in required_columns.items():

            if column not in columns:

                connection.execute(
                    f"ALTER TABLE tickets ADD COLUMN {column} {data_type}"
                )

        connection.commit()


create_table()


# ==========================================
# 5. LOAD ML MODEL
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


if not MODEL_PATH.exists():

    st.error("ML model not found. Train the model first.")
    st.stop()

model = load_model()


# ==========================================
# 6. DATABASE FUNCTIONS
# ==========================================

def save_ticket(data):

    with sqlite3.connect(DB_PATH) as connection:

        connection.execute("""
            INSERT INTO tickets
            (
                message,
                category,
                sentiment,
                urgency,
                response,
                timestamp,
                confidence
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            data["message"],
            data["category"],
            data["sentiment"],
            data["urgency"],
            data["response"],
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            data["confidence"]
        ))

        connection.commit()


def get_tickets():

    with sqlite3.connect(DB_PATH) as connection:

        return pd.read_sql_query(
            "SELECT * FROM tickets ORDER BY id DESC",
            connection
        )


# ==========================================
# 7. URGENCY DETECTION
# ==========================================

def detect_urgency(message):

    urgent_words = [
        "urgent",
        "immediately",
        "emergency",
        "as soon as possible",
        "critical",
        "locked",
        "cannot access"
    ]

    message = message.lower()

    if any(word in message for word in urgent_words):
        return "High"

    elif any(word in message for word in [
        "soon",
        "delay",
        "waiting"
    ]):
        return "Medium"

    return "Low"


# ==========================================
# 8. AUTOMATED RESPONSE SUGGESTION
# ==========================================

def generate_response(category):

    responses = {

        "Billing":
            "We apologize for the billing issue. "
            "Our support team will review your payment "
            "and assist you.",

        "Account":
            "We are happy to help with your account. "
            "Please follow the account recovery process "
            "or contact our support team.",

        "Technical":
            "Thank you for reporting this technical issue. "
            "Our technical team will investigate it.",

        "Delivery":
            "We apologize for the delivery issue. "
            "Our team will check the delivery status "
            "and provide an update."
    }

    return responses.get(
        category,
        "Thank you for contacting customer support. "
        "Our team will assist you."
    )


# ==========================================
# 9. SIDEBAR BRANDING
# ==========================================

with st.sidebar:

    st.markdown(
        "<h2 style='color:#172554;'>🤖 AI Support</h2>",
        unsafe_allow_html=True
    )

    st.caption("Customer Support Intelligence")

    st.divider()

    st.markdown("### Navigation")

    st.markdown(
        "Explore your dashboard, ticket history, "
        "analytics and exports."
    )

    st.divider()

    st.markdown("### Technology Stack")

    st.markdown("""
    - Python
    - Scikit-learn
    - NLP / TF-IDF
    - Sentiment Analysis
    - Streamlit
    - SQLite
    - Plotly
    """)


# ==========================================
# 10. DASHBOARD HEADER
# ==========================================

st.title("🤖 AI Customer Support Intelligence")

st.markdown(
    "Intelligent ticket classification, customer "
    "sentiment and support analytics."
)

st.divider()


# ==========================================
# 11. DASHBOARD METRICS
# ==========================================

df = get_tickets()

total_tickets = len(df)

high_priority = (
    (df["urgency"] == "High").sum()
    if not df.empty else 0
)

negative_tickets = (
    (df["sentiment"] == "Negative").sum()
    if not df.empty else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("📩 Total Tickets", total_tickets)
col2.metric("🚨 High Priority", int(high_priority))
col3.metric("⚠️ Negative Sentiment", int(negative_tickets))


# ==========================================
# 12. CUSTOMER TICKET ANALYSIS
# ==========================================

st.divider()

st.header("🎫 Customer Ticket Analysis")

st.caption(
    "Enter a customer message to classify and analyze it."
)

ticket_message = st.text_area(
    "Customer Message",
    placeholder=(
        "Example: My payment was deducted twice. "
        "I need a refund urgently."
    ),
    height=120
)


if st.button("🔍 Analyze Ticket", use_container_width=True):

    if not ticket_message.strip():

        st.warning("Please enter a customer message.")

    else:

        category = model.predict([ticket_message])[0]

        probabilities = model.predict_proba(
            [ticket_message]
        )[0]

        confidence = float(max(probabilities) * 100)

        sentiment_result = analyze_sentiment(ticket_message)

        sentiment = sentiment_result["sentiment"]

        urgency = detect_urgency(ticket_message)

        response = generate_response(category)

        st.session_state["analysis"] = {
            "message": ticket_message,
            "category": category,
            "sentiment": sentiment,
            "sentiment_score": sentiment_result["score"],
            "sentiment_confidence": sentiment_result["confidence"],
            "urgency": urgency,
            "response": response,
            "confidence": confidence
        }

        st.session_state["saved"] = False


# ==========================================
# 13. DISPLAY ANALYSIS RESULTS
# ==========================================

if "analysis" in st.session_state:

    result = st.session_state["analysis"]

    st.success("Ticket analyzed successfully!")

    st.subheader("Analysis Results")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Category", result["category"])
    c2.metric("Sentiment", result["sentiment"])
    c3.metric("Urgency", result["urgency"])

    c4.metric(
        "Category Confidence",
        f'{result["confidence"]:.2f}%'
    )

    st.progress(
        min(result["confidence"] / 100, 1.0)
    )

    st.caption(
        "Category confidence is the model's estimated "
        "prediction probability, not a guarantee."
    )

    st.divider()

    st.subheader("🧠 Advanced Sentiment Analysis")

    s1, s2 = st.columns(2)

    s1.metric(
        "Sentiment Score",
        result["sentiment_score"]
    )

    s2.metric(
        "Sentiment Strength Indicator",
        f'{result["sentiment_confidence"]}%'
    )

    st.caption(
        "Sentiment strength is a rule-based indicator, "
        "not a calibrated probability."
    )

    if result["sentiment"] == "Positive":

        st.success("Positive customer sentiment detected.")

    elif result["sentiment"] == "Negative":

        st.error("Negative customer sentiment detected.")

    else:

        st.info("Neutral customer sentiment detected.")

    st.subheader("💬 Suggested Customer Response")

    st.info(result["response"])

    if not st.session_state.get("saved", False):

        if st.button(
            "💾 Save Analyzed Ticket",
            use_container_width=True
        ):

            save_ticket(result)

            st.session_state["saved"] = True

            st.success("Ticket saved successfully!")

            st.rerun()

    else:

        st.success("This ticket has already been saved.")


# ==========================================
# 14. RECENT CUSTOMER TICKETS
# ==========================================

st.divider()

st.header("📂 Recent Customer Tickets")

df = get_tickets()

if df.empty:

    st.info("No tickets available yet.")

else:

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 15. SUPPORT ANALYTICS
# ==========================================

if not df.empty:

    st.divider()

    st.header("📊 Support Analytics")

    left, right = st.columns(2)

    with left:

        category_data = (
            df["category"]
            .value_counts()
            .rename_axis("Category")
            .reset_index(name="Tickets")
        )

        fig1 = px.bar(
            category_data,
            x="Category",
            y="Tickets",
            color="Category",
            text="Tickets",
            title="Tickets by Category",
            color_discrete_sequence=[
                "#2563EB",
                "#16A34A",
                "#7C3AED",
                "#0D9488"
            ]
        )

        st.plotly_chart(fig1, use_container_width=True)

    with right:

        sentiment_data = (
            df["sentiment"]
            .value_counts()
            .rename_axis("Sentiment")
            .reset_index(name="Tickets")
        )

        fig2 = px.pie(
            sentiment_data,
            names="Sentiment",
            values="Tickets",
            hole=0.45,
            title="Customer Sentiment Distribution",
            color="Sentiment",
            color_discrete_map={
                "Positive": "#16A34A",
                "Neutral": "#2563EB",
                "Negative": "#E05252"
            }
        )

        st.plotly_chart(fig2, use_container_width=True)

    urgency_data = (
        df["urgency"]
        .value_counts()
        .rename_axis("Urgency")
        .reset_index(name="Tickets")
    )

    fig3 = px.bar(
        urgency_data,
        x="Urgency",
        y="Tickets",
        color="Urgency",
        text="Tickets",
        title="Ticket Urgency Distribution",
        color_discrete_map={
            "High": "#E05252",
            "Medium": "#D97706",
            "Low": "#16A34A"
        }
    )

    st.plotly_chart(fig3, use_container_width=True)


# ==========================================
# 16. CSV EXPORT
# ==========================================

st.divider()

st.header("📥 Export Customer Support Data")

if not df.empty:

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Tickets as CSV",
        data=csv_data,
        file_name="customer_support_data.csv",
        mime="text/csv",
        width="stretch"
    )

else:

    st.info("No records available for export.")


# ==========================================
# 17. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px;">
        <p style="color:#64748B;">
        AI Customer Support Intelligence
        <br>
        Built with Python | Machine Learning |
        Streamlit | SQLite | Plotly
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
