from pydantic import BaseModel, EmailStr, EmailStr, Field, model_validator
from typing import Optional, List
from datetime import date


class CreateSenderSchema(BaseModel):
    phone_number:                       Optional[str] = Field(None, example="+12 34567890", min_length=7, max_length=20)
    country:                            str = Field(..., example="United Kingdom", min_length=2, max_length=80)
    is_company:                         bool = False


    # Optional fields for company information when is_company is True
    company_name:                       Optional[str] = Field(None, example="Doe Enterprises", min_length=2, max_length=200)
    company_registration_number:        Optional[str] = Field(None, example="12345678", min_length=5, max_length=50)
    vat_number:                         Optional[str] = Field(None, example="GB123456789", min_length=5, max_length=50)
    company_address:                    Optional[str] = Field(None, example="123 Main Street, London, UK", min_length=10, max_length=200)
    postal_code_company:                Optional[str] = Field(None, example="SW1A 1AA", min_length=2, max_length=20)
    city:                               Optional[str] = Field(None, example="London", min_length=2, max_length=80)
    country_of_registration:            Optional[str] = Field(None, example="United Kingdom", min_length=2, max_length=80)

    # Validation to ensure company fields are provided if is_company is True
    @model_validator(mode="after")
    def validate_company_fields(self):
        if self.is_company and not self.company_name:
            raise ValueError("company_name is required when is_company is True.")
        return self
    
