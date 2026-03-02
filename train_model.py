import pandas as pd
import numpy as np
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# -----------------------------
# Load Dataset
# -----------------------------
data = pd.read_csv("dataset/heart.csv")

print("Dataset Loaded Successfully")

# -----------------------------
# Drop unnecessary columns
# -----------------------------
if "id" in data.columns:
    data.drop("id", axis=1, inplace=True)

if "dataset" in data.columns:
    data.drop("dataset", axis=1, inplace=True)

# -----------------------------
# Convert Target Column
# -----------------------------
data["num"] = data["num"].apply(lambda x: 1 if x > 0 else 0)

# -----------------------------
# Encode categorical columns
# -----------------------------
label_encoder = LabelEncoder()

for col in data.columns:
    if data[col].dtype == "object":
        data[col] = label_encoder.fit_transform(data[col])

# -----------------------------
# Handle Missing Values
# -----------------------------
data.fillna(data.mean(), inplace=True)

# -----------------------------
# Split Data
# -----------------------------
X = data.drop("num", axis=1)
y = data["num"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# Train Model
# -----------------------------
model = RandomForestClassifier()
model.fit(X_train, y_train)

print("Model Training Completed")

# -----------------------------
# Accuracy
# -----------------------------
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# -----------------------------
# Save Model
# -----------------------------
os.makedirs("model", exist_ok=True)

joblib.dump(model, "model/heart_model.pkl")

print("Model Saved Successfully!")
