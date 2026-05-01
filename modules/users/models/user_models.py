from sqlalchemy import Column, Enum, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from config.connection import Base
from enum import Enum as SAEnum


class UserRole(str, SAEnum):
    USER = "user"
    ADMIN = "admin"



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
    # role as enum: "user" or "admin"
    role = Column(Enum(UserRole), default=UserRole.USER, nullable=False)
    bio = Column(String, nullable=True)

    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}')>"
    

    # relationship to sender profile
    sender_profile = relationship("Sender", back_populates="user", uselist=False)