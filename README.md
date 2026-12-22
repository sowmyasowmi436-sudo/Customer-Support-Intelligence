# AI Customer Support Intelligence

**An AI-powered customer support ticket classification and analytics system built using Machine Learning, NLP and Streamlit.**

AI Customer Support Intelligence analyzes customer messages, predicts their categories, identifies sentiment and urgency, and generates suggested responses through an interactive dashboard.

---

## Project Overview

Customer support teams receive large numbers of messages every day. Manually organizing and analyzing these messages can be time-consuming.

This project uses Machine Learning and Natural Language Processing (NLP) to automate customer ticket analysis and provide useful insights through an interactive dashboard.

The application supports offline model predictions using a locally stored trained model.

---

## Key Features

- **Ticket Classification:** Automatically classifies customer messages into four categories.
- **Sentiment Analysis:** Identifies Positive, Negative and Neutral customer sentiment.
- **Urgency Detection:** Identifies ticket priority using rule-based logic.
- **Suggested Responses:** Generates relevant responses based on ticket categories.
- **Ticket History:** Stores and displays previously analyzed tickets.
- **Search and Filtering:** Search tickets and filter them by category.
- **Interactive Analytics:** Visualizes ticket distribution, sentiment, urgency and confidence.
- **Data Export:** Downloads ticket records in CSV and Excel formats.
- **Offline Prediction:** Uses a locally stored ML model without requiring cloud-based AI APIs.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web application |
| Scikit-learn | Machine Learning |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| SQLite | Database management |
| Joblib | Model serialization |
| Openpyxl | Excel export |
| TF-IDF | Text feature extraction |
| Logistic Regression | Ticket classification |

---

## Machine Learning Implementation

The project uses a text classification pipeline to identify customer support ticket categories.

**Model details:**

- Algorithm: Logistic Regression
- Feature extraction: TF-IDF Vectorization
- N-gram range: Unigrams and Bigrams
- Dataset size: 160 synthetic customer support messages
- Training records: 120
- Testing records: 40
- Categories: Billing, Account, Delivery and Technical
- Test accuracy: 95%

### Model Performance

```text
Test Accuracy: 95.00%

Categories:
1. Billing
2. Account
3. Delivery
4. Technical
```

*The reported accuracy is based on a held-out test split of a synthetic dataset. Performance on real-world customer messages may differ.*

---

## Dashboard Preview

### 1. Overview Dashboard

Displays overall ticket statistics, category distribution, sentiment distribution and recent tickets.

![Overview Dashboard](screenshots/overview.png)

### 2. Ticket History

Allows users to view, search and filter previously analyzed customer support tickets.

![Ticket History](screenshots/ticket_history.png)

### 3. Analytics Dashboard

Provides interactive visualizations for ticket categories, sentiment, urgency and model confidence.

![Analytics Dashboard](screenshots/analytics.png)

### 4. Export Data

Allows users to download customer support records in CSV and Excel formats.

![Export Data](screenshots/export_data.png)

---

## Project Structure

```text
Customer-Support-Intelligence/
│
├── app.py
│
├── data/
│   ├── support_tickets.csv
│   └── support_tickets_expanded.csv
│
├── models/
│   └── ticket_classifier.pkl
│
├── src/
│   ├── generate_dataset.py
│   ├── train_model.py
│   └── sentiment_analyzer.py
│
├── database/
│
├── pages/
│   ├── 1_Overview.py
│   ├── 2_Ticket_History.py
│   ├── 3_Analytics.py
│   └── 4_Export_Data.py
│
├── screenshots/
│   ├── overview.png
│   ├── ticket_history.png
│   ├── analytics.png
│   └── export_data.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation and Setup

### Prerequisites

- Python
- pip package manager
- Git

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Customer-Support-Intelligence
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

---

## Future Enhancements

- Improve classification using larger and independently collected datasets.
- Add multilingual customer support analysis.
- Explore advanced NLP and deep learning models.
- Improve urgency detection.
- Add more detailed customer support performance insights.
- Introduce additional visualization and reporting features.

---

## Project Highlights

- End-to-end Machine Learning implementation.
- Interactive multi-page Streamlit dashboard.
- Text classification using NLP.
- Database integration with SQLite.
- Data visualization and export functionality.
- Local model inference without cloud AI APIs.

---

## Author

**N. Sowmya**

B.Tech – Artificial Intelligence and Data Science

**Project:** AI Customer Support Intelligence

---

*Developed as a Machine Learning and Data Science portfolio project.*