from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from step3_split import get_split_data
from step4_preprocess import build_preprocessor

def train_baseline_model():
    X_train, X_test, y_train, y_test = get_split_data()
    model = Pipeline(steps=[
        ("preprocessor", build_preprocessor()),
        ("classifier", LogisticRegression(max_iter=1000, random_state=42))
    ])
    model.fit(X_train, y_train)
    return model, X_train, X_test, y_train, y_test

if __name__ == "__main__":
    model, X_train, X_test, y_train, y_test = train_baseline_model()
    y_pred_test = model.predict(X_test)
    print("Step 5 complete (Logistic Regression)!")
    print("Test predictions produced:", len(y_pred_test))
