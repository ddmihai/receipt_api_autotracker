import pytest
from pydantic import ValidationError
from modules.sender_profile.schemas.sender_schema import CreateSenderSchema

def test_valid_individual():
    sender = CreateSenderSchema(
        full_name="John Doe",
        email="john@example.com",
        country="United Kingdom",
        is_company=False
    )
    assert sender.full_name == "John Doe"

def test_company_without_name_fails():
    with pytest.raises(ValidationError):
        CreateSenderSchema(
            full_name="John Doe",
            email="john@example.com",
            country="United Kingdom",
            is_company=True
            # company_name missing — should fail
        )

def test_company_with_name_passes():
    sender = CreateSenderSchema(
        full_name="John Doe",
        email="john@example.com",
        country="United Kingdom",
        is_company=True,
        company_name="Doe Enterprises"
    )
    assert sender.company_name == "Doe Enterprises"