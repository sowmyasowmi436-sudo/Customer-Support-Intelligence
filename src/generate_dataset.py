
import pandas as pd
from pathlib import Path


# ==========================================
# 1. PROJECT PATH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = DATA_DIR / "support_tickets_expanded.csv"


# ==========================================
# 2. CUSTOMER SUPPORT DATASET
# ==========================================

data = [

    # ======================================
    # BILLING - 40 EXAMPLES
    # ======================================

    ("Please process my refund", "Billing"),
    ("I paid but my order payment is showing failed", "Billing"),
    ("There is an unexpected charge on my account", "Billing"),
    ("I need help with my billing statement", "Billing"),
    ("My money has not been refunded", "Billing"),
    ("Why was I charged twice for one order?", "Billing"),
    ("I want to cancel my subscription payment", "Billing"),
    ("My card payment was unsuccessful", "Billing"),
    ("The refund status is still pending", "Billing"),
    ("I need a copy of my invoice", "Billing"),

    ("My payment was deducted twice", "Billing"),
    ("I need a refund for my order", "Billing"),
    ("I was charged an incorrect amount", "Billing"),
    ("My subscription payment failed", "Billing"),
    ("Why is my invoice showing extra charges?", "Billing"),
    ("I cannot download my payment receipt", "Billing"),
    ("My refund has not been credited", "Billing"),
    ("I was billed after cancelling my plan", "Billing"),
    ("The transaction is still pending", "Billing"),
    ("Please explain the additional fee", "Billing"),

    ("My credit card was charged incorrectly", "Billing"),
    ("I want to check my outstanding balance", "Billing"),
    ("The payment gateway declined my transaction", "Billing"),
    ("I was charged for a cancelled order", "Billing"),
    ("Please send me my monthly invoice", "Billing"),
    ("My wallet balance was deducted", "Billing"),
    ("The refund amount is incorrect", "Billing"),
    ("I need assistance with subscription charges", "Billing"),
    ("My bank account was debited but payment failed", "Billing"),
    ("I want to dispute a transaction", "Billing"),

    ("Why is my bill higher this month?", "Billing"),
    ("I have not received my payment confirmation", "Billing"),
    ("Please verify my recent transaction", "Billing"),
    ("My payment is stuck in processing", "Billing"),
    ("I need to update my billing details", "Billing"),
    ("The invoice contains an incorrect amount", "Billing"),
    ("My refund is taking too long", "Billing"),
    ("I accidentally made a duplicate payment", "Billing"),
    ("The checkout charged me an extra fee", "Billing"),
    ("Please help me with my payment receipt", "Billing"),


    # ======================================
    # ACCOUNT - 40 EXAMPLES
    # ======================================

    ("I am unable to sign in", "Account"),
    ("My password is not working", "Account"),
    ("I need to recover my account", "Account"),
    ("I cannot change my profile details", "Account"),
    ("My login credentials are incorrect", "Account"),
    ("I want to deactivate my account", "Account"),
    ("I am having trouble with account verification", "Account"),
    ("My account access is restricted", "Account"),
    ("I need to change my registered email", "Account"),
    ("I forgot my account password", "Account"),

    ("I cannot login to my account", "Account"),
    ("Unable to reset my password", "Account"),
    ("My account is locked", "Account"),
    ("I want to update my email address", "Account"),
    ("I cannot verify my account", "Account"),
    ("My profile information is incorrect", "Account"),
    ("I forgot my username", "Account"),
    ("I cannot access my account settings", "Account"),
    ("My account verification failed", "Account"),
    ("Please help me change my password", "Account"),

    ("I need to create a new account", "Account"),
    ("My login session keeps expiring", "Account"),
    ("I want to update my phone number", "Account"),
    ("I cannot receive my verification code", "Account"),
    ("My account has been temporarily suspended", "Account"),
    ("How can I delete my profile?", "Account"),
    ("I need to change my account username", "Account"),
    ("My registered mobile number is incorrect", "Account"),
    ("I cannot complete account registration", "Account"),
    ("Please help me recover my username", "Account"),

    ("I am unable to access my profile", "Account"),
    ("My account details need updating", "Account"),
    ("I did not receive the OTP for login", "Account"),
    ("I want to enable two-step verification", "Account"),
    ("My account was logged out automatically", "Account"),
    ("I cannot edit my personal information", "Account"),
    ("Please help me unlock my account", "Account"),
    ("My email verification link has expired", "Account"),
    ("I want to change my registered phone number", "Account"),
    ("I am having problems creating an account", "Account"),


    # ======================================
    # TECHNICAL - 40 EXAMPLES
    # ======================================

    ("The app crashes whenever I open it", "Technical"),
    ("I keep receiving a server error", "Technical"),
    ("The website is very slow", "Technical"),
    ("I cannot upload documents", "Technical"),
    ("The application is not responding", "Technical"),
    ("I am facing a software bug", "Technical"),
    ("The page displays a blank screen", "Technical"),
    ("The system keeps disconnecting", "Technical"),
    ("I cannot open the application", "Technical"),
    ("The website keeps freezing", "Technical"),

    ("My application keeps crashing", "Technical"),
    ("The website is showing an error", "Technical"),
    ("The application is running slowly", "Technical"),
    ("The page is not loading properly", "Technical"),
    ("I am unable to upload a file", "Technical"),
    ("The application freezes frequently", "Technical"),
    ("I found a technical error during checkout", "Technical"),
    ("The website is not responding", "Technical"),
    ("The mobile application stopped working", "Technical"),
    ("I am getting an unexpected system error", "Technical"),

    ("The app closes unexpectedly", "Technical"),
    ("My dashboard is not loading", "Technical"),
    ("The software displays an internal error", "Technical"),
    ("I cannot download the application report", "Technical"),
    ("The page keeps refreshing automatically", "Technical"),
    ("The application is showing a network error", "Technical"),
    ("My browser cannot load the website", "Technical"),
    ("The search feature is not functioning", "Technical"),
    ("The system is displaying incorrect information", "Technical"),
    ("I am experiencing a technical glitch", "Technical"),

    ("The application is stuck on the loading screen", "Technical"),
    ("The website layout is broken", "Technical"),
    ("The file upload feature is failing", "Technical"),
    ("The application suddenly stopped responding", "Technical"),
    ("I cannot access the dashboard because of an error", "Technical"),
    ("The software is not synchronizing data", "Technical"),
    ("My screen goes blank when I open the app", "Technical"),
    ("The application keeps showing error messages", "Technical"),
    ("The website takes too long to load", "Technical"),
    ("I am facing a problem with the application interface", "Technical"),


    # ======================================
    # DELIVERY - 40 EXAMPLES
    # ======================================

    ("My shipment is taking too long", "Delivery"),
    ("The courier has not delivered my parcel", "Delivery"),
    ("I need an update on my shipment", "Delivery"),
    ("My package has not been shipped yet", "Delivery"),
    ("The delivery person went to the wrong address", "Delivery"),
    ("My parcel is missing", "Delivery"),
    ("I received someone else's package", "Delivery"),
    ("When will my order reach me?", "Delivery"),
    ("My shipment tracking is stuck", "Delivery"),
    ("The package was delivered to the wrong location", "Delivery"),

    ("My delivery has not arrived", "Delivery"),
    ("My package is delayed", "Delivery"),
    ("The tracking information is not updating", "Delivery"),
    ("I received the wrong product", "Delivery"),
    ("My order was marked delivered but not received", "Delivery"),
    ("The delivery address is incorrect", "Delivery"),
    ("My package arrived damaged", "Delivery"),
    ("I want to know my delivery date", "Delivery"),
    ("The courier has not contacted me", "Delivery"),
    ("My order is still being processed", "Delivery"),

    ("Where is my parcel currently?", "Delivery"),
    ("My order has not reached the destination", "Delivery"),
    ("The courier service has delayed my shipment", "Delivery"),
    ("I want to track my package", "Delivery"),
    ("My delivery status has not changed", "Delivery"),
    ("The delivery agent could not find my address", "Delivery"),
    ("My order is out for delivery but has not arrived", "Delivery"),
    ("The parcel was returned without delivery", "Delivery"),
    ("I received an incomplete package", "Delivery"),
    ("Please provide an update about my order shipment", "Delivery"),

    ("My package is stuck at the sorting facility", "Delivery"),
    ("The estimated delivery date has passed", "Delivery"),
    ("I want to reschedule my delivery", "Delivery"),
    ("The courier delivered my order to another person", "Delivery"),
    ("My shipment tracking number is not working", "Delivery"),
    ("The delivery was cancelled unexpectedly", "Delivery"),
    ("My parcel has not moved from the warehouse", "Delivery"),
    ("I need help locating my missing order", "Delivery"),
    ("The package arrived later than expected", "Delivery"),
    ("Please confirm when my shipment will arrive", "Delivery")

]


# ==========================================
# 3. CREATE DATAFRAME
# ==========================================

df = pd.DataFrame(
    data,
    columns=["message", "category"]
)


# ==========================================
# 4. DATA CLEANING
# ==========================================

df["message"] = df["message"].str.strip()
df["category"] = df["category"].str.strip()

df = df.drop_duplicates(
    subset=["message", "category"]
)

df = df.dropna(
    subset=["message", "category"]
)


# ==========================================
# 5. SAVE DATASET
# ==========================================

df.to_csv(
    OUTPUT_PATH,
    index=False
)


# ==========================================
# 6. DISPLAY RESULTS
# ==========================================

print("Dataset created successfully!")

print("\nTotal tickets:", len(df))

print("\nCategory distribution:")

print(
    df["category"].value_counts()
)

print("\nDataset saved at:")

print(OUTPUT_PATH)
