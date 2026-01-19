import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load Excel
data = pd.read_excel(
    r'C:\Users\austi\Downloads\customer data.xlsx',
    engine='openpyxl'
)

# Handle missing data (future-proof)
data["monthly_charges"] = data["monthly_charges"].fillna(data["monthly_charges"].mean())
data["support_tickets"] = data["support_tickets"].fillna(data["support_tickets"].mean())

# Encode categorical variable
data = pd.get_dummies(
    data,
    columns=["contract_type"],
    drop_first=True
)

# Features / target
X = data.drop(["customer_id", "churn"], axis=1)
y = data["churn"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification report:\n", classification_report(y_test, y_pred))

# Sanity checks
print(data.info())
print(data.head())
print(data.isnull().sum())
