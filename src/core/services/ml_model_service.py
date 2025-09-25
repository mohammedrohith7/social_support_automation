# src/core/services/ml_model_service.py
import joblib
import pandas as pd
import logging

logger = logging.getLogger(__name__)

MODEL_PATH = "ml_models/saved_models/eligibility_classifier.joblib"

class EligibilityModelService:
    def __init__(self, model_path: str):
        try:
            self.model = joblib.load(model_path)
            logger.info("Eligibility model loaded successfully.")
        except FileNotFoundError:
            logger.error(f"Model file not found at {model_path}. Please train the model first.")
            self.model = None

    def predict(self, applicant_data: dict) -> dict:
        if not self.model:
            return {
                "decision": "Error",
                "confidence_score": 0.0,
                "reason": "Model not loaded."
            }

        try:
            # Prepare data in the same format used for training
            input_df = pd.DataFrame([applicant_data])
            
            # Ensure columns are in the correct order
            input_df = input_df[['total_monthly_income', 'family_size']]

            prediction = self.model.predict(input_df)[0]
            probabilities = self.model.predict_proba(input_df)[0]

            decision = "Eligible" if prediction == 1 else "Not Eligible"
            confidence_score = float(max(probabilities))

            return {
                "decision": decision,
                "confidence_score": round(confidence_score, 2)
            }
        except Exception as e:
            logger.error(f"Error during model prediction: {e}")
            return {
                "decision": "Error",
                "confidence_score": 0.0,
                "reason": str(e)
            }

# Create a single instance to be used by the app
model_service = EligibilityModelService(MODEL_PATH)