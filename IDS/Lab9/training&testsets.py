import pandas as pd
import numpy as nb
import os 
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, ConfusionMatrixDisplay
)
print("==============================================================================================\n")
print("Step 2. Select features (X) and target (y)")


#Load the dataset and replace invalid '#NUM!' strings with NaN (found in Lab 08)
df = pd.read_csv("IDS/Lab8/waterQuality.csv", na_values=["#NUM!"])

# Drop rows with missing target values and cast target to integer
target = "is_safe"
df = df.dropna(subset=[target]).copy()
df[target] = df[target].astype(int)

print("=> Display dataset overview and inspect data issues")
print("Dataset shape:", df.shape)
print("\nMissing values per column:\n", df.isnull().sum()[df.isnull().sum() > 0])
print("\nTarget class distribution:\n", df[target].value_counts(normalize=True))

print("=> Define X (Features) and y (Target)")
print("Exclude 'is_safe' and engineered columns from Lab 08 (if present) to prevent multicollinearity")
cols_to_exclude = [target, "total_nitrogen", "ammonia_imputed"]
X = df.drop(columns=[c for c in cols_to_exclude if c in df.columns])
y = df[target]

print("\nSelected Features (20):", list(X.columns))
      
print("================================================================================================")

print("Step 3. Create training and test sets")

# 1. Load and clean data (from Step 2)
current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "..", "Lab8", "waterQuality.csv")
df = pd.read_csv(file_path, na_values=["#NUM!"])

target = "is_safe"
df = df.dropna(subset=[target]).copy()
df[target] = df[target].astype(int)

X = df.drop(columns=[target])
y = df[target]

# 2. Split data into 80% Train and 20% Test (Step 3)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)

#Step 4 – Build a leakage-free preprocessing pipeline


# Build a preprocessing pipeline for all 20 numerical features
preprocessor = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

print(preprocessor)

#Step 5 – Train a model and make predictions


# Combine preprocessing pipeline with Logistic Regression
model = Pipeline(steps=[
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000, random_state=42))
])

# Fit the model and generate predictions
model.fit(X_train, y_train)
y_pred_train = model.predict(X_train)
y_pred_test = model.predict(X_test)

print("Number of test predictions produced:", len(y_pred_test))



# 1. Train a Majority-Class Baseline Model
dummy = DummyClassifier(strategy="most_frequent")
dummy.fit(X_train, y_train)
y_pred_dummy = dummy.predict(X_test)

# 2. Compute evaluation metrics
results = pd.DataFrame({
    "Metric": ["Accuracy", "Precision", "Recall", "F1-Score"],
    "Dummy Baseline (Test)": [
        accuracy_score(y_test, y_pred_dummy),
        precision_score(y_test, y_pred_dummy, zero_division=0),
        recall_score(y_test, y_pred_dummy, zero_division=0),
        f1_score(y_test, y_pred_dummy, zero_division=0)
    ],
    "Logistic Regression (Train)": [
        accuracy_score(y_train, y_pred_train),
        precision_score(y_train, y_pred_train, zero_division=0),
        recall_score(y_train, y_pred_train, zero_division=0),
        f1_score(y_train, y_pred_train, zero_division=0)
    ],
    "Logistic Regression (Test)": [
        accuracy_score(y_test, y_pred_test),
        precision_score(y_test, y_pred_test, zero_division=0),
        recall_score(y_test, y_pred_test, zero_division=0),
        f1_score(y_test, y_pred_test, zero_division=0)
    ]
})
print(results.to_string(index=False))

# 3. Plot Confusion Matrix
fig, ax = plt.subplots(figsize=(6, 5))
ConfusionMatrixDisplay.from_predictions(
    y_test, y_pred_test, display_labels=["Unsafe (0)", "Safe (1)"], cmap="Blues", ax=ax
)
plt.title("Confusion Matrix - Logistic Regression (Test Set)")
plt.show()

