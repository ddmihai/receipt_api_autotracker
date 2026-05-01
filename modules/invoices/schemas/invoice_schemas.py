from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import date



class CustomerDetails(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str]
    first_line_address: Optional[str]
    postcode: Optional[str]

class CreateInvoiceSchema(BaseModel):
