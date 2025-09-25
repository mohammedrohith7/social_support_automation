# src/schemas/application_schemas.py (Updated)

from pydantic import BaseModel, Field
from typing import Optional

class ApplicantDetails(BaseModel):
    full_name: Optional[str] = Field(None, description="The full name of the applicant")
    email_address: Optional[str] = Field(None, description="The email address of the applicant")
    phone_number: Optional[str] = Field(None, description="The phone number of the applicant")
    address: Optional[str] = Field(None, description="The full residential address of the applicant")
    total_monthly_income: Optional[float] = Field(None, description="The total monthly income reported")

    class Config:
        # Use 'json_schema_extra' for Pydantic V2
        json_schema_extra = {
            "example": {
                "full_name": "John Doe",
                "email_address": "john.doe@example.com",
                "phone_number": "+1-555-123-4567",
                "address": "123 Main St, Anytown, USA 12345",
                "total_monthly_income": 4500.50,
            }
        }