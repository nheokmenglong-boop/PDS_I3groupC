import matplotlib.pyplot as plt
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, ConfusionMatrixDisplay
from step5_train import train_baseline_model

def evaluate():
    model, X_train, X_test, y_train, y_test = train_baseline_model()

    dummy = DummyClassifier(strategy="most_frequent")
    dummy.fit(X_train, y_train)

    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    y_pred_dummy = dummy.predict(X_test)

    print("Step 6 complete (Classification Metrics)!")
    print(f"Train -> Acc: {accuracy_score(y_train, y_pred_train):.4f} | F1: {f1_score(y_train, y_pred_train):.4f}")
    print(f"Test  -> Acc: {accuracy_score(y_test, y_pred_test):.4f} | Precision: {precision_score(y_test, y_pred_test):.4f} | Recall: {recall_score(y_test, y_pred_test):.4f} | F1: {f1_score(y_test, y_pred_test):.4f}")
    print(f"Dummy -> Acc: {accuracy_score(y_test, y_pred_dummy):.4f} | F1: {f1_score(y_test, y_pred_dummy):.4f}")

    ConfusionMatrixDisplay.from_estimator(model, X_test, y_test, cmap="Blues")
    plt.title("Logistic Regression - Test Confusion Matrix")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    evaluate()
