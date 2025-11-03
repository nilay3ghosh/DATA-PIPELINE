# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 17:27:46 2025

@author: USER
"""

"""
ETL Pipeline for Data Preprocessing, Transformation, and Loading
Tools used: pandas, scikit-learn

"""

# -----------------------------
# 1️⃣ Import Libraries
# -----------------------------
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

# -----------------------------
# 2️⃣ Configuration
# -----------------------------
RAW_DATA_PATH = "D:\\MACHINE_LEARNING___PYTHON\\DATAPIPELINE_DEVELOPMENT\\data\\raw\\input_data.csv"
PROCESSED_DATA_DIR = "data/processed"
os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)

# -----------------------------
# 3️⃣ Load (Extract) the Data
# -----------------------------
print("📥 Loading raw data...")
df = pd.read_csv(RAW_DATA_PATH)

print("\nRaw Data Snapshot:")
print(df.head())

# -----------------------------
# 4️⃣ Identify Column Types
# -----------------------------
numeric_features = df.select_dtypes(include=['int64', 'float64']).columns
categorical_features = df.select_dtypes(include=['object']).columns

print(f"\nNumeric Features: {list(numeric_features)}")
print(f"Categorical Features: {list(categorical_features)}")

# -----------------------------
# 5️⃣ Define Preprocessing Steps
# -----------------------------
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="mean")),      # handle missing numeric values
    ("scaler", StandardScaler())                      # scale numeric features
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),  # fill missing categorical values
    ("encoder", OneHotEncoder(handle_unknown="ignore"))    # one-hot encode
])

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# -----------------------------
# 6️⃣ Define Full Pipeline
# -----------------------------
etl_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor)
])

# -----------------------------
# 7️⃣ Split Data
# -----------------------------
X = df.drop(columns=["target"]) if "target" in df.columns else df
y = df["target"] if "target" in df.columns else None

if y is not None:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
else:
    X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)
    y_train = y_test = None

# -----------------------------
# 8️⃣ Transform Data
# -----------------------------
print("\n⚙️ Running transformations...")
X_train_processed = etl_pipeline.fit_transform(X_train)
X_test_processed = etl_pipeline.transform(X_test)

# Convert back to DataFrame for saving
X_train_processed = pd.DataFrame(X_train_processed)
X_test_processed = pd.DataFrame(X_test_processed)

# -----------------------------
# 9️⃣ Save (Load) Processed Data
# -----------------------------
X_train_processed.to_csv(os.path.join(PROCESSED_DATA_DIR, "X_train.csv"), index=False)
X_test_processed.to_csv(os.path.join(PROCESSED_DATA_DIR, "X_test.csv"), index=False)

if y_train is not None:
    y_train.to_csv(os.path.join(PROCESSED_DATA_DIR, "y_train.csv"), index=False)
    y_test.to_csv(os.path.join(PROCESSED_DATA_DIR, "y_test.csv"), index=False)

print("\n✅ ETL process completed successfully!")
print(f"Processed data saved in: {PROCESSED_DATA_DIR}")
