from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.connection import Base


class Sender(Base):
    __tablename__ = 'senders'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    phone_number = Column(String(20), nullable=True)

    country = Column(String(80), nullable=False)
    is_company = Column(Boolean, default=False)

    company_name = Column(String(200), nullable=True)
    company_registration_number = Column(String(100), nullable=True)
    vat_number = Column(String(100), nullable=True)
    company_address = Column(String(200), nullable=True)
    postal_code_company = Column(String(20), nullable=True)
    city = Column(String(80), nullable=True)
    country_of_registration = Column(String(80), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", back_populates="sender_profile")