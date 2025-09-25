# ml_models/training/train_model.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib
import os

def train():
    """Creates mock data, trains a model, and saves it."""
    # 1. Create Mock Data
    data = {
        'total_monthly_income': [1500, 2500, 3500, 4500, 5500, 6500, 8000, 10000, 12000, 15000],
        'family_size': [5, 4, 3, 2, 4, 1, 2, 3, 1, 2],
        'eligible': [1, 1, 1, 1, 0, 1, 0, 0, 0, 0]  # 1 = Eligible, 0 = Not Eligible
    }
    df = pd.DataFrame(data)

    # 2. Define Features (X) and Target (y)
    X = df[['total_monthly_income', 'family_size']]
    y = df['eligible']

    # 3. Train the Model
    print("Training a Logistic Regression model...")
    model = LogisticRegression(random_state=42)
    model.fit(X, y)
    print("Model training complete.")

    # 4. Save the Model
    output_dir = "ml_models/saved_models"
    os.makedirs(output_dir, exist_ok=True)
    model_path = os.path.join(output_dir, "eligibility_classifier.joblib")
    joblib.dump(model, model_path)
    print(f"Model saved successfully to: {model_path}")

if __name__ == "__main__":
    train()