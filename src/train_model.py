
import pandas as pd
import joblib

from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "support_tickets_expanded.csv"
MODEL_PATH = BASE_DIR / "models" / "ticket_classifier.pkl"

MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. LOAD DATASET
# ==========================================

print("Loading customer support dataset...")

df = pd.read_csv(DATA_PATH)

# Remove missing and duplicate records
df = df.dropna(subset=["message", "category"])
df = df.drop_duplicates(subset=["message", "category"])

df["message"] = df["message"].astype(str).str.strip()
df["category"] = df["category"].astype(str).str.strip()

df = df[
    (df["message"] != "") &
    (df["category"] != "")
]

print("\nDataset Overview:")
print("Total records:", len(df))
print("\nCategory Distribution:")
print(df["category"].value_counts())


# ==========================================
# 3. PREPARE DATA
# ==========================================

X = df["message"]
y = df["category"]

if y.nunique() < 2:
    raise ValueError("Dataset must contain at least two categories.")

if y.value_counts().min() < 2:
    raise ValueError(
        "Each category needs at least two records for stratified splitting."
    )


# ==========================================
# 4. TRAIN-TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# ==========================================
# 5. BUILD IMPROVED ML PIPELINE
# ==========================================

model = Pipeline([

    (
        "tfidf",
        TfidfVectorizer(
            ngram_range=(1, 2),
            max_features=5000,
            sublinear_tf=True,
            strip_accents="unicode"
        )
    ),

    (
        "classifier",
        LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=42
        )
    )

])


# ==========================================
# 6. TRAIN MODEL
# ==========================================

print("\nTraining AI ticket classifier...")

model.fit(X_train, y_train)

print("Training completed!")


# ==========================================
# 7. MODEL EVALUATION
# ==========================================

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\n================================")
print("       MODEL PERFORMANCE")
print("================================")

print(f"\nAccuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


# ==========================================
# 8. CONFUSION MATRIX
# ==========================================

labels = model.classes_

matrix = confusion_matrix(
    y_test,
    predictions,
    labels=labels
)

confusion_df = pd.DataFrame(
    matrix,
    index=labels,
    columns=labels
)

print("\nConfusion Matrix:")
print(confusion_df)


# ==========================================
# 9. SAVE TRAINED MODEL
# ==========================================

joblib.dump(model, MODEL_PATH)

print("\n================================")
print("MODEL SAVED SUCCESSFULLY!")
print("================================")

print("Model location:", MODEL_PATH)
