from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from config.connection import get_db
from modules.users.schemas.user_schemas import CreateUserRequest, UserResponse
from modules.users.services.user_services import UserService


user_router = APIRouter()



@user_router.post("/signup", response_model=UserResponse, status_code=201)
def signup(payload: CreateUserRequest, db: Session = Depends(get_db)):
    return UserService.signup(data=payload, db=db)