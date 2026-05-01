from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
import bcrypt

from modules.users.models.user_models import User
from modules.users.schemas.user_schemas import CreateUserRequest



class UserService:
    @staticmethod
    def hash_password(password: str) -> str:
        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    @staticmethod
    def verify_password(plain: str, hashed: str) -> bool:
        return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))



    # Create user
    @staticmethod
    def signup(data: CreateUserRequest, db: Session) -> User:
        # Normalize email 
        email = data.email.strip().lower()
        existing_user = db.query(User).filter(User.email == email).first()
        if existing_user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
        try:
            new_user = User(
                email=email,
                full_name=data.full_name.strip(),
                hashed_password=UserService.hash_password(data.password),
                bio=data.bio.strip() if data.bio else None,
                role=data.role)
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            return new_user
        except SQLAlchemyError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create user"
            )
        
        