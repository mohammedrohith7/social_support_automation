from fastapi import FastAPI, File, UploadFile, Depends
from typing import List
import logging
from sqlalchemy.orm import Session

# Import database components
from src.database import models, session
from src.database.session import engine

# Import services and schemas
from src.core.services.document_processor import process_document
from src.core.services.llm_service import get_structured_data, generate_recommendation_text
from src.core.services.ml_model_service import model_service
from src.schemas.application_schemas import ApplicantDetails

# This line creates the database tables if they don't exist
models.Base.metadata.create_all(bind=engine)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Social Support AI Workflow API",
    description="API for automating social security application processing.",
    version="1.0.0"
)

@app.get("/", tags=["Root"])
async def read_root():
    """A simple endpoint to confirm the API is running."""
    return {"message": "Welcome to the Social Support AI Workflow API!"}

@app.post("/applications/submit", tags=["Applications"])
async def submit_application(
    files: List[UploadFile] = File(...),
    db: Session = Depends(session.get_db)
):
    """
    Receives documents, extracts data, saves it, assesses eligibility, and generates a recommendation.
    """
    # 1. Process documents to get raw text
    combined_text = ""
    for file in files:
        combined_text += await process_document(file) + "\n\n"

    if not combined_text.strip():
        return {"error": "No text could be extracted from the documents."}
        
    # 2. Extract structured data using LLM
    structured_data = get_structured_data(combined_text, ApplicantDetails)
    applicant_details = ApplicantDetails(**structured_data)
    
    # 3. Save to database
    db_application = models.Application(**applicant_details.dict())
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    logger.info(f"Successfully saved application {db_application.id} for {db_application.full_name}")

    # 4. Perform Eligibility Check using ML model
    model_input = {
        "total_monthly_income": applicant_details.total_monthly_income,
        "family_size": 3 # Mock value, to be replaced later
    }
    eligibility_result = model_service.predict(model_input)
    logger.info(f"Eligibility check result: {eligibility_result}")

    # 5. Generate Final Recommendation using LLM
    recommendation_text = generate_recommendation_text(
        applicant_details.dict(), eligibility_result
    )
    logger.info("Generated final recommendation.")

    return {
        "message": "Application submitted and assessed successfully!",
        "application_id": db_application.id,
        "saved_data": applicant_details.dict(),
        "eligibility_assessment": eligibility_result,
        "recommendation": recommendation_text
    }