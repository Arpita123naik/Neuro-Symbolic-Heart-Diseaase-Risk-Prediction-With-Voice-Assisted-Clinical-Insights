# predictor/model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

def train_model():
    # Load full UCI CSV
    df = pd.read_csv("heart.csv")

    # Convert target to binary (0 = no disease, 1 = disease)
    df["target"] = df["target"].apply(lambda x: 1 if x > 0 else 0)

    # Features and target
    X = df.drop("target", axis=1)
    y = df["target"]

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Save model for later use
    joblib.dump(model, "heart_model.pkl")

    # Print accuracy
    accuracy = model.score(X_test, y_test)
    print("Model trained! Accuracy:", accuracy)

    return model, X.columns.tolist()