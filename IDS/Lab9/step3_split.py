from sklearn.model_selection import train_test_split
from step2_features import get_features_target

def get_split_data():
    X, y = get_features_target()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    return X_train, X_test, y_train, y_test

if __name__ == "__main__":
    X_train, X_test, y_train, y_test = get_split_data()
    print("Step 3 complete (Stratified Classification Split)!")
    print("Training set shape:", X_train.shape)
    print("Test set shape:", X_test.shape)
