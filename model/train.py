import os
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

def run_training_pipeline(data_path: str = None, model_output_path: str = '/opt/model/rf_model.joblib'):
    print("🚀 Starting ML Training Pipeline...")

    # For demonstration, we'll generate synthetic data if no path is provided
    # In a real environment, this would pull from S3, Snowflake, or a database.
    if data_path is None or not os.path.exists(data_path):
        print("Generating synthetic classification data...")
        X = np.random.rand(1000, 5)
        y = (X[:, 0] + X[:, 1] > 1).astype(int)
        df = pd.DataFrame(X, columns=[f"feature_{i}" for i in range(5)])
        df['target'] = y
    else:
        df = pd.read_csv(data_path)

    X = df.drop(columns=['target'])
    y = df['target']

    # Train Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train Model
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    preds = model.predict(X_test)
    accuracy = accuracy_score(y_test, preds)
    print(f"✅ Model trained successfully. Accuracy: {accuracy:.4f}")

    # Ensure output directory exists
    os.makedirs(os.path.dirname(model_output_path), exist_ok=True)

    # Save Model
    joblib.dump(model, model_output_path)
    print(f"💾 Model saved to {model_output_path}")

    return {"accuracy": accuracy, "model_path": model_output_path}

if __name__ == "__main__":
    run_training_pipeline()
