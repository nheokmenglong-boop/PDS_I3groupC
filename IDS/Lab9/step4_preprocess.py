from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from step3_split import get_split_data

def build_preprocessor():
    return Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

if __name__ == "__main__":
    X_train, X_test, _, _ = get_split_data()
    preprocessor = build_preprocessor()
    X_train_processed = preprocessor.fit_transform(X_train)
    print("Step 4 complete!")
    print("Processed X_train shape:", X_train_processed.shape)
