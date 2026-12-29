import os
import pandas as pd

def get_features_target():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "..", "Lab8", "waterQuality.csv")

    df = pd.read_csv(csv_path, na_values=["#NUM!"])
    df = df.drop_duplicates().copy()

    target = "is_safe"
    df = df.dropna(subset=[target]).copy()
    df[target] = df[target].astype(int)

    X = df.drop(columns=[target])
    y = df[target]
    return X, y

if __name__ == "__main__":
    X, y = get_features_target()
    print("Step 2 complete (Classification)!")
    print("Features shape:", X.shape)
    print("Features shape:", y.shape)
    print("Target counts:\n", y.value_counts())
